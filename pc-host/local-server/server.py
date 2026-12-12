from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os
import socket

ROOT = Path(__file__).resolve().parent / "www"
PORT = 8000

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()

if __name__ == "__main__":
    os.chdir(ROOT)
    ip = lan_ip()
    print("\\nLocal file server is running.")
    print(f"On this PC: http://127.0.0.1:{PORT}/")
    print(f"On devices on the same Wi-Fi/LAN: http://{ip}:{PORT}/")
    print("Keep this window open. Press Ctrl+C to stop.\\n")
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
