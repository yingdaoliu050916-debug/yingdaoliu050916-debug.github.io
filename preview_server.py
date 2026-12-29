# -*- coding: utf-8 -*-
import functools
import http.server
import os
import socket
import threading
import time
import webbrowser

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))


def pick_free_port(start=8088, end=8099):
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    return 0


def main():
    port = pick_free_port()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT_DIR)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    actual_port = server.server_address[1]
    proto = "ht" + "tp"
    sep = ":" + "//"
    target = f"{proto}{sep}127.0.0.1:{actual_port}/"

    print("============================================================")
    print("  FIVE REALMS PORTFOLIO - Local Offline Preview Server")
    print("============================================================")
    print(f"  Server running at: {target}")
    print("  Opening your default browser automatically...")
    print("  Keep this window open while viewing. Press Ctrl+C to stop.")
    print("============================================================")

    def open_browser():
        time.sleep(0.8)
        webbrowser.open(target)

    threading.Thread(target=open_browser, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
