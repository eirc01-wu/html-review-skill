#!/usr/bin/env python3
"""Inspect html-review-skill HTML/JSON artifacts without executing their content."""

import argparse
import json
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path


class EmbeddedJSONParser(HTMLParser):
    """Extract JSON script islands using HTMLParser, including literal </script> in strings.

    HTML's raw-text rules normally close a script at the first </script>.  For legacy
    annotated files which did not escape that sequence in JSON strings, an apparent
    closing tag is retained and parsing continues until the accumulated payload is
    valid JSON.  New exports should still escape '<' as \\u003c.
    """

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.targets = {"ai-annotations", "ai-review"}
        self.values = {}
        self.errors = {}
        self.active = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if self.active is not None:
            # Only relevant while recovering a legacy unescaped JSON string.
            self.parts.append(self.get_starttag_text() or "")
            return
        if tag.lower() != "script":
            return
        attributes = dict(attrs)
        if attributes.get("id") in self.targets and attributes.get("type", "").lower() == "application/json":
            self.active = attributes["id"]
            self.parts = []

    def handle_data(self, data):
        if self.active is not None:
            self.parts.append(data)

    def handle_entityref(self, name):
        if self.active is not None:
            self.parts.append("&%s;" % name)

    def handle_charref(self, name):
        if self.active is not None:
            self.parts.append("&#%s;" % name)

    def handle_endtag(self, tag):
        if self.active is None or tag.lower() != "script":
            if self.active is not None:
                self.parts.append("</%s>" % tag)
            return
        payload = "".join(self.parts)
        try:
            self.values[self.active] = json.loads(payload)
        except json.JSONDecodeError:
            # It may be a literal closing tag inside a legacy JSON string.
            self.parts.append("</script>")
            return
        self.active = None
        self.parts = []

    def finish(self):
        self.close()
        if self.active is not None:
            self.errors[self.active] = "invalid or unterminated JSON script"
            self.active = None


def parse_json_text(text, path):
    try:
        value = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError("坏 JSON：%s（行 %d，列 %d）" % (exc.msg, exc.lineno, exc.colno)) from exc
    if not isinstance(value, dict):
        raise ValueError("JSON 顶层必须是对象：%s" % path)
    return value


def annotation_summary(item, route=None):
    if not isinstance(item, dict):
        return {"page": route or "/", "status": "open", "kind": "arrow", "text": str(item)}
    return {
        "uid": item.get("uid"),
        "id": item.get("id"),
        "status": item.get("status") or "open",
        "kind": item.get("kind") or "arrow",
        "page": item.get("page") or route or "/",
        "text": item.get("text") or "",
        "target": item.get("target"),
    }


def merge_pages(data):
    pages = data.get("pages") if isinstance(data.get("pages"), dict) else {}
    merged = []
    for route, items in pages.items():
        if isinstance(items, list):
            merged.extend((item, route) for item in items)
    if not pages and isinstance(data.get("annotations"), list):
        merged.extend((item, data.get("activePage") or "/") for item in data["annotations"])
    return pages, merged


def inspect_package(data, open_only=False):
    pages, merged = merge_pages(data)
    filtered = [(item, route) for item, route in merged if not open_only or not isinstance(item, dict) or item.get("status", "open") == "open"]
    summaries = [annotation_summary(item, route) for item, route in filtered]
    status_counts = Counter((item.get("status") or "open") if isinstance(item, dict) else "open" for item, _ in merged)
    kind_counts = Counter((item.get("kind") or "arrow") if isinstance(item, dict) else "arrow" for item, _ in merged)
    route_counts = Counter(route for _, route in merged)
    result = {
        "kind": data.get("format", "json"),
        "name": data.get("name"),
        "version": data.get("version"),
        "schemaVersion": data.get("schemaVersion"),
        "editorVersion": data.get("editorVersion"),
        "reviewId": data.get("reviewId"),
        "parentReviewId": data.get("parentReviewId"),
        "revisionRound": data.get("revisionRound"),
        "sourceHash": data.get("sourceHash"),
        "sourceHashAlgo": data.get("sourceHashAlgo"),
        "activePage": data.get("activePage"),
        "frameSize": data.get("frameSize"),
        "pageOrigin": data.get("pageOrigin"),
        "has_source_html": bool(data.get("sourceHtml")),
        "source_html_chars": len(data.get("sourceHtml") or ""),
        "remarks": data.get("remarks") or "",
        "has_voice_raw": bool(data.get("remarksVoiceRaw")),
        "remarksVoiceSegments": data.get("remarksVoiceSegments") or [],
        "pages": dict(route_counts),
        "status_counts": {key: status_counts.get(key, 0) for key in ("open", "resolved", "wont_fix")},
        "annotation_kinds": dict(kind_counts),
        "annotation_count": len(merged),
        "returned_annotation_count": len(summaries),
        "annotations": summaries,
        "instructions": data.get("instructions", ""),
    }
    return result


def inspect_html(text, path, open_only=False):
    parser = EmbeddedJSONParser()
    try:
        parser.feed(text)
        parser.finish()
    except Exception as exc:
        raise ValueError("HTML 内嵌 JSON 解析失败：%s" % exc) from exc
    result = {
        "path": str(path),
        "kind": "html",
        "bytes": len(text.encode("utf-8")),
        "has_app": 'class="app"' in text,
        "annotations": [],
    }
    annotations = parser.values.get("ai-annotations")
    if isinstance(annotations, list):
        if open_only:
            annotations = [item for item in annotations if not isinstance(item, dict) or item.get("status", "open") == "open"]
        result["annotations"] = [annotation_summary(item) for item in annotations]
        result["annotation_count"] = len(result["annotations"])
    review = parser.values.get("ai-review")
    if isinstance(review, dict):
        result["review"] = {"format": review.get("format"), "version": review.get("version"), "name": review.get("name")}
        result["remarks"] = review.get("remarks", "")
        items = review.get("annotations") if isinstance(review.get("annotations"), list) else []
        if open_only:
            items = [item for item in items if not isinstance(item, dict) or item.get("status", "open") == "open"]
        result["annotations"] = [annotation_summary(item) for item in items]
        result["annotation_count"] = len(items)
    result.update(parser.errors)
    return result


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="HTML、标注 HTML、审阅预览 HTML 或 JSON 文件")
    parser.add_argument("--extract-html", metavar="OUT_PATH", help="将审阅包内 sourceHtml 写入指定文件")
    parser.add_argument("--open-only", action="store_true", help="仅输出 status 为 open 的批注")
    parser.add_argument("--compact", action="store_true", help="输出单行紧凑 JSON")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    path = Path(args.file).expanduser()
    try:
        if not path.is_file():
            raise ValueError("文件不存在或不是普通文件：%s" % path)
        text = path.read_text(encoding="utf-8")
        data = None
        if path.suffix.lower() == ".json":
            data = parse_json_text(text, path)
            if data.get("format") == "prototype-ai-package":
                result = inspect_package(data, args.open_only)
            else:
                pages, merged = merge_pages(data)
                items = merged if merged else [(item, data.get("activePage") or "/") for item in data.get("annotations", []) if isinstance(data.get("annotations"), list)]
                if args.open_only:
                    items = [(item, route) for item, route in items if not isinstance(item, dict) or item.get("status", "open") == "open"]
                result = {"path": str(path), "kind": data.get("format", "json"), "name": data.get("name"), "version": data.get("version"), "pages": {route: len(value) for route, value in pages.items() if isinstance(value, list)}, "annotations": [annotation_summary(item, route) for item, route in items], "has_html": bool(data.get("html") or data.get("source"))}
        else:
            result = inspect_html(text, path, args.open_only)
        result["path"] = str(path)
        if args.extract_html:
            if not data or data.get("format") != "prototype-ai-package" or not isinstance(data.get("sourceHtml"), str):
                raise ValueError("--extract-html 仅适用于包含 sourceHtml 的 prototype-ai-package JSON")
            output = Path(args.extract_html).expanduser()
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(data["sourceHtml"], encoding="utf-8")
            result["extracted_html"] = str(output)
        print(json.dumps(result, ensure_ascii=False, indent=None if args.compact else 2, separators=(",", ":") if args.compact else None))
        return 0
    except (ValueError, OSError, UnicodeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc), "path": str(path)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
