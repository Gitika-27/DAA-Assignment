"""
Time Complexity Growth Visualizer
DAA Assignment-1, Q3
Flask + HTML/CSS + JavaScript (Chart.js)

Run with:
    pip install flask
    python app.py
Then open http://127.0.0.1:5000 in your browser.
"""

import math
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)


def compute_series(max_n: int):
    """Compute O(1), O(log n), O(n), O(n log n), O(n^2) for n = 1..max_n."""
    n_values = list(range(1, max_n + 1))
    o_1 = [1 for _ in n_values]
    o_log_n = [math.log2(n) if n > 0 else 0 for n in n_values]
    o_n = [n for n in n_values]
    o_n_log_n = [n * math.log2(n) if n > 1 else 0 for n in n_values]
    o_n2 = [n ** 2 for n in n_values]

    return {
        "n": n_values,
        "O(1)": o_1,
        "O(log n)": o_log_n,
        "O(n)": o_n,
        "O(n log n)": o_n_log_n,
        "O(n^2)": o_n2,
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/data")
def api_data():
    """Returns growth-rate data for the requested value of n."""
    try:
        max_n = int(request.args.get("n", 20))
    except (TypeError, ValueError):
        max_n = 20

    # Keep things sane / responsive
    max_n = max(2, min(max_n, 1000))

    data = compute_series(max_n)
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
