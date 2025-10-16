from flask import Flask, render_template

app = Flask(__name__)

# 模擬資料庫
posts = [
    {
        "id": 1,
        "title": "第一次寫 Flask！",
        "author": "Yu Hi",
        "content": "今天我用 Flask 建了一個小小的部落格，超簡單～"
    },
    {
        "id": 2,
        "title": "Flask Template 教學",
        "author": "Mindy",
        "content": "Jinja2 模板語法可以讓我們輕鬆將資料注入 HTML，非常方便！"
    }
]

# 首頁 — 顯示所有文章
@app.route('/')
def index():
    return render_template('index.html', posts=posts)

# 單篇文章頁面
@app.route('/post/<int:post_id>')
def post(post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    if post:
        return render_template('post.html', post=post)
    else:
        return "找不到這篇文章", 404

if __name__ == '__main__':
    app.run(debug=True)
