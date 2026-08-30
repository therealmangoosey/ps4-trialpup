#!/usr/bin/env python3
"""
LAN static server for the PS4 13.02 exploit host.

Usage:
    python3 serve.py [port]        # default port 8080

Run this on the PC that shares your home network with the PS4, then open
the printed URL (http://<your-lan-ip>:<port>/) in the PS4 web browser.

Stdlib only — no dependencies. Binds 0.0.0.0 so the PS4 can reach it.
"""
import os
import socket
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
ROOT = os.path.dirname(os.path.abspath(__file__))


class PS4HostHandler(SimpleHTTPRequestHandler):
    # Payload/exploit files the scene ships use extensions the stdlib MIME
    # table sometimes gets wrong — pin them.
    EXTENSIONS = {
        ".bin": "application/octet-stream",
        ".elf": "application/octet-stream",
        ".lua": "text/plain; charset=utf-8",
        ".js": "text/javascript; charset=utf-8",
        ".mjs": "text/javascript; charset=utf-8",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def guess_type(self, path):
        ext = os.path.splitext(path)[1].lower()
        if ext in self.EXTENSIONS:
            return self.EXTENSIONS[ext]
        return super().guess_type(path)

    def end_headers(self):
        # Exploit files get swapped often — never let the PS4 browser cache them.
        self.send_header("Cache-Control", "no-store, must-revalidate")
        # Some chains fetch payloads via XHR from subfolders; don't get in the way.
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stderr.write("[ps4host] %s - %s\n" % (self.address_string(), fmt % args))


def lan_ips():
    """Best-effort list of LAN IPv4 addresses (UDP connect trick, no packets sent)."""
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ips.add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if not ip.startswith("127."):
                ips.add(ip)
    except OSError:
        pass
    return sorted(ips) or ["<your-pc-ip>"]


def main():
    server = ThreadingHTTPServer(("0.0.0.0", PORT), PS4HostHandler)
    print("PS4 exploit host — serving %s" % ROOT)
    print()
    print("On the PS4 web browser, open one of:")
    for ip in lan_ips():
        print("    http://%s:%d/" % (ip, PORT))
    print()
    print("Ready. Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
        server.server_close()


if __name__ == "__main__":
    main()
