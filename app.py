from flask import Flask, request

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-900 text-white flex items-center justify-center min-h-screen">
  <div class="bg-gray-800 p-6 rounded-xl shadow-xl w-80">
    <h2 class="text-2xl font-bold mb-4 text-center">スマホ電卓</h2>

    <form action="/calc" class="space-y-3">
      <input name="a" placeholder="数値1"
        class="w-full p-3 rounded bg-gray-700 text-white">

      <select name="op"
        class="w-full p-3 rounded bg-gray-700 text-white">
        <option value="+">+</option>
        <option value="-">-</option>
        <option value="*">*</option>
        <option value="/">/</option>
      </select>

      <input name="b" placeholder="数値2"
        class="w-full p-3 rounded bg-gray-700 text-white">

      <button class="w-full bg-blue-500 hover:bg-blue-600 p-3 rounded font-bold">
        計算する
      </button>
    </form>

    {result}
  </div>
</body>
</html>
"""

@app.route("/")
def index():
    return html.format(result="")

@app.route("/calc")
def calc():
    try:
        a = float(request.args.get("a"))
        op = request.args.get("op")
        b = float(request.args.get("b"))

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                result = "エラー: 0で割れません"
            else:
                result = a / b
        else:
            result = "エラー: 演算子が不正です"

        return html.format(result=f"<div class='text-center mt-4 text-xl font-bold'>結果: {result}</div>")

    except:
        return html.format(result="<div class='text-center mt-4 text-xl font-bold'>エラー: 入力が不正です</div>")

app.run(host="0.0.0.0", port=5000)
