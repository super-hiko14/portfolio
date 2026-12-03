# プレビュー用のかんたんなサーバー(python -m http.server とほぼ同じ)
# ちがうのは「キャッシュしないで」とブラウザに伝えるところだけ。
# これで、ファイルを書きかえたあと ?v= をつけなくても、毎回いちばん新しいものが表示される。
import http.server
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        super().end_headers()


if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("", PORT), NoCacheHandler).serve_forever()
