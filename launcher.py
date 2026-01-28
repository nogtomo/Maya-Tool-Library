import http.server
import socketserver
import json
import os
import webbrowser
import socket

# --- 設定 ---
DEFAULT_PORT = 8000
DATA_FILE = "data.json"

# データファイルの初期化
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump([], f, ensure_ascii=False, indent=2)

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    
    def do_POST(self):
        try:
            # --- 保存処理 (/save) のみ残す ---
            if self.path == '/save':
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length).decode('utf-8')
                json_data = json.loads(post_data)
                
                with open(DATA_FILE, 'w', encoding='utf-8') as f:
                    json.dump(json_data, f, ensure_ascii=False, indent=2)
                
                self.respond(200, "Save Success")
                print(">> [SAVE] Data Saved Successfully.")
            else:
                self.send_error(404, "Not Found")

        except Exception as e:
            print(f"!! [ERROR] {e}")
            self.send_error(500, str(e))

    def respond(self, code, message):
        self.send_response(code)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(message.encode('utf-8'))

    # キャッシュ無効化
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

# --- ポート自動探索 ---
def find_free_port(start_port):
    port = start_port
    while port < start_port + 100:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('localhost', port)) != 0:
                return port
        port += 1
    raise RuntimeError("No free ports found.")

if __name__ == "__main__":
    PORT = find_free_port(DEFAULT_PORT)
    socketserver.TCPServer.allow_reuse_address = True

    print("-" * 50)
    print(f"MAYA Tool Library (Lite) Running...")
    print(f"URL: http://localhost:{PORT}")
    print("-" * 50)

    try:
        with socketserver.TCPServer(("", PORT), CustomHandler) as httpd:
            webbrowser.open(f"http://localhost:{PORT}")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")