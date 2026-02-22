#!/usr/bin/env python3
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class FallbackHandler(SimpleHTTPRequestHandler):
    def _apply_fallback(self):
        if self.path in ('', '/'):
            self.path = '/index.html'
            return
        requested = self.translate_path(self.path)
        if not os.path.exists(requested):
            self.path = '/index.html'

    def do_GET(self):
        # Serve index.html for root and any unknown path to avoid preview 404s.
        self._apply_fallback()
        return super().do_GET()

    def do_HEAD(self):
        self._apply_fallback()
        return super().do_HEAD()


if __name__ == '__main__':
    port = int(os.environ.get('PORT', '8000'))
    host = os.environ.get('HOST', '0.0.0.0')
    server = ThreadingHTTPServer((host, port), FallbackHandler)
    print(f'Serving on http://{host}:{port}')
    server.serve_forever()
