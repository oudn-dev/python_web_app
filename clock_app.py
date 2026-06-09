# app.py
import webview
import os
import sys

# --- グローバル変数 ---
window = None

# --- APIクラス (JavaScriptから呼び出し可能) ---
class Api:
    def exit_app(self):
        global window
        if window:
            window.destroy()

# --- パス解決 ---
def get_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# --- メイン実行ブロック ---
if __name__ == '__main__':
    # APIインスタンスを作成
    api = Api()

    # 1. pywebviewウィンドウを作成
    window = webview.create_window(
        'Digital Clock',
        get_path('static/index.html'),
        width=800,
        height=600,
        js_api=api
    )

    # ウィンドウが閉じられた際のイベントハンドラ
    def on_closing():
        # ウィンドウを閉じることを許可し、プロセス終了はwebview.start()の後に任せる
        return True

    window.events.closing += on_closing

    # 2. pywebviewのイベントループを開始 (メインスレッドはここでブロックされる)
    try:
        webview.start(gui='qt')
    except Exception as e:
        print(f"Error starting webview: {e}")

    # 3. webview終了後、プロセス全体を終了
    sys.exit(0)