"""Run on the Jetson with python3 button_bridge.py /dev/ttyACM0."""
import argparse
import json
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import serial

page = Path(__file__).with_name("index.html")
state = {"press": 0, "held": False}
lock = threading.Lock()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/button":
            with lock:
                content = json.dumps(state).encode()
            mime = "application/json"
        elif self.path in ("/", "/index.html"):
            content = page.read_bytes()
            mime = "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, *args):
        pass

def run(port):
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = "http://127.0.0.1:8765/"
    print("Listening for the button at", url, flush=True)
    opened = False
    while True:
        try:
            with serial.Serial(port, 115200, timeout=1) as device:
                while True:
                    line = device.readline().strip()
                    if line not in (b"PTT_DOWN", b"PTT_UP"):
                        continue
                    down = line == b"PTT_DOWN"
                    with lock:
                        if down and not state["held"]:
                            state["press"] += 1
                        state["held"] = down
                    if down and not opened:
                        opened = webbrowser.open(url)
        except serial.SerialException as error:
            with lock:
                state["held"] = False
            print(error, flush=True)
            time.sleep(2)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("port")
    run(parser.parse_args().port)
