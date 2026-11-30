"""Serve the one completed candidate archive to the local QEMU NAT."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re

archive = Path(__file__).parent / 'installers/native-repair-delta.zip'
size = archive.stat().st_size


class Handler(BaseHTTPRequestHandler):
    def respond(self, send_body):
        if self.path != '/' + archive.name:
            self.send_error(404)
            return
        start = 0
        end = size - 1
        requested = self.headers.get('Range')
        if requested:
            match = re.fullmatch(r'bytes=(\d+)-(\d*)', requested)
            if not match:
                self.send_error(416)
                return
            start = int(match[1])
            end = min(end, int(match[2])) if match[2] else end
            if not 0 <= start <= end:
                self.send_error(416)
                return
        remaining = end - start + 1
        self.send_response(206 if requested else 200)
        self.send_header('Content-Length', str(remaining))
        self.send_header('Accept-Ranges', 'bytes')
        if requested:
            self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.end_headers()
        if not send_body:
            return
        try:
            with archive.open('rb') as source:
                source.seek(start)
                while remaining:
                    chunk = source.read(min(remaining, 1024 * 1024))
                    if not chunk:
                        raise OSError('Archive ended before its declared size')
                    self.wfile.write(chunk)
                    remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass  # The client can resume from the bytes already saved.

    def do_GET(self):
        self.respond(send_body=True)

    def do_HEAD(self):
        self.respond(send_body=False)


ThreadingHTTPServer(('127.0.0.1', 48180), Handler).serve_forever()
