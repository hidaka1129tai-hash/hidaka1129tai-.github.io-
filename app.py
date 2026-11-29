import os
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

memos = []

HTML = """
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>シンプルメモ帳</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 40px auto; padding: 0 20px; }
        form { display: flex; gap: 10px; margin-bottom: 20px; }
        input[type="text"] { flex: 1; padding: 8px; font-size: 16px; }
        button { padding: 8px 16px; font-size: 16px; cursor: pointer; }
        ul { list-style: none; padding: 0; }
        li { background: #f4f4f4; margin-bottom: 8px; padding: 10px; border-radius: 4px; display: flex; justify-content: space-between; }
    </style>
</head>
<body>
    <h1>シンプルメモ帳</h1>
    <form method="POST" action="/add">
        <input type="text" name="content" placeholder="メモを入力..." required>
        <button type="submit">追加</button>
    </form>
    <ul>
        {% for memo in memos %}
        <li>
            <span>{{ memo }}</span>
            <form method="POST" action="/delete/{{ loop.index0 }}" style="margin:0;">
                <button type="submit" style="padding: 2px 8px; font-size: 12px;">削除</button>
            </form>
        </li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, memos=memos)

@app.route("/add", methods=["POST"])
def add():
    content = request.form.get("content")
    if content:
        memos.append(content)
    return redirect("/")

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    if 0 <= index < len(memos):
        memos.pop(index)
    return redirect("/")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
