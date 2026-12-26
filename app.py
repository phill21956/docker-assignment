
import os
import random
from datetime import datetime, timezone

from flask import Flask, render_template_string, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL",
    "sqlite:///love_calculator.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# Database model
class Calculation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    second_name = db.Column(db.String(100), nullable=False)
    percentage = db.Column(db.Integer, nullable=False)
    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #fff0f5;
            text-align: center;
            padding: 40px 15px;
        }

        .container {
            background: white;
            max-width: 450px;
            margin: auto;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 4px 15px #0001;
        }

        input, button {
            width: 90%;
            padding: 12px;
            margin: 10px 0;
            border-radius: 8px;
            border: 1px solid #ddd;
            box-sizing: border-box;
        }

        button {
            background: #e91e63;
            color: white;
            border: none;
            cursor: pointer;
        }

        .result {
            color: #e91e63;
            font-size: 24px;
            font-weight: bold;
        }

        .history {
            margin-top: 25px;
            text-align: left;
        }
    </style>
</head>

<body>
<div class="container">
    <h1>❤️ Love Calculator</h1>
    <p>Discover your compatibility!</p>

    <form method="POST">
        <input name="first_name"
               placeholder="Enter first name" required>

        <input name="second_name"
               placeholder="Enter second name" required>

        <button type="submit">Calculate Love</button>
    </form>

    {% if result is not none %}
        <div class="result">
            {{ first_name }} + {{ second_name }}
            <br>
            {{ result }}% ❤️
        </div>
    {% endif %}

    <div class="history">
        <h3>Recent Calculations</h3>

        {% for item in history %}
            <p>
                {{ item.first_name }} + {{ item.second_name }}
                = {{ item.percentage }}%
            </p>
        {% else %}
            <p>No calculations yet.</p>
        {% endfor %}
    </div>
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    first_name = ""
    second_name = ""

    if request.method == "POST":
        first_name = request.form["first_name"].strip()
        second_name = request.form["second_name"].strip()

        if not first_name or not second_name:
            return "Please enter both names.", 400

        result = random.randint(50, 100)

        calculation = Calculation(
            first_name=first_name,
            second_name=second_name,
            percentage=result
        )

        db.session.add(calculation)
        db.session.commit()

    history = Calculation.query.order_by(
        Calculation.id.desc()
    ).limit(10).all()

    return render_template_string(
        HTML,
        result=result,
        first_name=first_name,
        second_name=second_name,
        history=history
    )


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(host="0.0.0.0", port=5000, debug=False)
