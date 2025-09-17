from flask import Flask, jsonify
from api.leaderboard import leaderboard_bp
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])
app.register_blueprint(leaderboard_bp)


@app.route("/")
def home():
    return jsonify({"message": "TFT Flask backend is running!"})

if __name__ == "__main__":
    app.run(debug=True)