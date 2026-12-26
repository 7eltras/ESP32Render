from flask import Flask, render_template, request, redirect
from datetime import datetime
import os

latest_temperature = None
temperature_history = []
app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template(
        "index.html",
        clicks=None,
        latest_temperature=latest_temperature,
        temps=temperature_history,
        now=datetime.now()
    )

@app.route("/add_temperature", methods=["POST"])
def add_temperature():
    global latest_temperature, temperature_history

    try:
        data = request.get_json()
        temperature = data.get("temperature")

        latest_temperature = temperature

        # зберігаємо останні 10 значень
        temperature_history.append({
            "value": temperature,
            "time": datetime.now()
        })

        if len(temperature_history) > 10:
            temperature_history.pop(0)

        return {"status": "ok"}, 200

    except Exception as e:
        print(f"Error: {e}")
        return {"status": "error"}, 500

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))  # Render використовує PORT
    app.run(host="0.0.0.0", port=port)
