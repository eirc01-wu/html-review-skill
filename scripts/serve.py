#!/usr/bin/env python3
"""Serve html-review-skill locally on loopback without hardcoded skill paths."""

import argparse
import functools
import http.server
import os
from pathlib import Path
import socket
import socketserver
import subprocess
import sys
import urllib.parse
import webbrowser

SKILL_DIR = Path(__file__).resolve().parents[1]
EDITOR_FILE = SKILL_DIR / "editor.html"


def port_free(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            sock.bind(("127.0.0.1", port))
            return True
        except OSError:
            return False


def pick_port(start, tries=20):
    for candidate in range(start, start + tries):
        if port_free(candidate):
            return candidate
    raise RuntimeError("端口 %d~%d 均被占用，请用 --port 指定空闲端口" % (start, start + tries - 1))


class ReusableTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


class EditorHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, root_dir=None, **kwargs):
        self.root_dir = str(root_dir)
        super().__init__(*args, directory=str(root_dir), **kwargs)

    def translate_path(self, path):
        parsed = urllib.parse.urlsplit(path)
        if parsed.path in ("/", "/editor", "/editor.html"):
            return str(EDITOR_FILE)
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        if os.environ.get("PROTOTYPE_EDITOR_SERVE_VERBOSE") == "1":
            super().log_message(fmt, *args)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=4174, help="起始端口（默认 4174，被占用自动顺延）")
    parser.add_argument("--root", default=os.getcwd(), help="工作区静态根目录（默认当前目录）")
    parser.add_argument("--voice", action="store_true", help="同时后台启动本地语音服务")
    parser.add_argument("--open", dest="open_browser", action="store_true", help="启动后在默认浏览器打开编辑器")
    args = parser.parse_args(argv)

    if not EDITOR_FILE.is_file():
        print("ERR: 找不到编辑器文件：%s" % EDITOR_FILE, file=sys.stderr)
        return 1

    root_dir = Path(args.root).expanduser().resolve()
    if not root_dir.is_dir():
        print("ERR: 工作区目录不存在：%s" % root_dir, file=sys.stderr)
        return 1

    if args.voice:
        start_script = SKILL_DIR / "scripts" / "start_voice_server.sh"
        if start_script.is_file():
            subprocess.run([str(start_script), "--background"], check=False)

    port = pick_port(args.port)
    url = "http://127.0.0.1:%d/editor.html" % port
    handler = functools.partial(EditorHandler, root_dir=root_dir)
    with ReusableTCPServer(("127.0.0.1", port), handler) as httpd:
        print("HTML Review Studio已就绪：%s" % url, flush=True)
        print("工作区根目录：%s" % root_dir, flush=True)
        if args.open_browser:
            try:
                webbrowser.open(url)
            except Exception:
                pass
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n已停止本地服务。", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
