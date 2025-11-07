#!/usr/bin/env python3
"""
Simple no-dependency HTTP server that responds "alive" on port 9997.
Run with: python3 this_script.py
Access via: curl http://localhost:9997 or browser.
"""

import http.server
import socketserver

PORT = 9997

class AliveHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Respond immediately with "alive" to any GET request
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.send_header('Content-Length', len('alive'))
        self.end_headers()
        self.wfile.write(b'alive')

    # Override other methods to keep it simple (optional)
    def do_POST(self):
        self.do_GET()  # Respond same to POST for simplicity

    # Log requests minimally
    def log_message(self, format, *args):
        pass  # Suppress console logs

# Start the server
with socketserver.TCPServer(("", PORT), AliveHandler) as httpd:
    print(f"Server running on port {PORT}. Hit Ctrl+C to stop.")
    print("Test with: curl http://localhost:9997")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")