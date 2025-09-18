from flask import Flask, jsonify
from api.leaderboard import leaderboard_bp
from api.summoner import summ_bp
from api.match import match_bp

from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])
app.register_blueprint(leaderboard_bp)
app.register_blueprint(summ_bp)
app.register_blueprint(match_bp)



@app.route("/")
def home():
    return jsonify({"message": "TFT Flask backend is running!"})

if __name__ == "__main__":
    app.run(debug=True)