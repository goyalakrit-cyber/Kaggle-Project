from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser


ROOT = Path(__file__).resolve().parent
ADDRESS = "127.0.0.1"
PORT = 8000


def main():
    handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT))
    with ThreadingHTTPServer((ADDRESS, PORT), handler) as server:
        url = f"http://{ADDRESS}:{PORT}/"
        print(f"ArcadeLab is running at {url}")
        print("Press Ctrl+C to stop the local server.")
        webbrowser.open_new_tab(url)
        server.serve_forever()


if __name__ == "__main__":
    main()
