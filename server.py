from flask import Flask, request, Response
import json
import os

app = Flask(__name__)

@app.route("/chat", methods=["GET", "POST"])
def chat():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        user_msg = data.get("message", "")
    else:
        user_msg = request.args.get("message", "")

    reply = f"你刚刚说的是: {user_msg}"

    return Response(
        json.dumps({"reply": reply}, ensure_ascii=False),
        content_type="application/json; charset=utf-8"
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=False)