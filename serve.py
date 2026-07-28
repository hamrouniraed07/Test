#!/usr/bin/env python3
"""Serve this folder over http://localhost:8000 so the microphone works.

Opening index.html directly as a file:// path blocks mic access in most
browsers. Run this instead:

    python3 serve.py

then open http://localhost:8000 in your browser.

NOTE: This file is only for LOCAL testing. Vercel serves index.html directly,
so serve.py is never used in production — it just sits in the repo.
"""
import http.server
import socketserver
import webbrowser

PORT = 8000

handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), handler) as httpd:
    url = f"http://localhost:{PORT}"
    print(f"Wildsmile test page running at {url}")
    print("Press Ctrl+C to stop.")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    httpd.serve_forever()