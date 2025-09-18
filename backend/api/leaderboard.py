from flask import Blueprint, jsonify, request
from dotenv import load_dotenv
import os
import requests
from api.summoner import get_summoner_name_by_puuid

load_dotenv()
riot_api_key = os.getenv("riot_api_key")

leaderboard_bp = Blueprint('leaderboard', __name__)

@leaderboard_bp.route("/leaderboard/challenger", methods=["GET"])
def get_leaderboard():
    # Placeholder data; replace with actual leaderboard logic
    api_url = "https://sg2.api.riotgames.com/tft/league/v1/challenger?queue=RANKED_TFT"
    header = {"X-Riot-Token": riot_api_key}
    response = requests.get(api_url, headers=header)
    leaderboard_data = response.json()
    entries = leaderboard_data["entries"] = leaderboard_data["entries"][:20]  # Limit to top 20 players

    #Attach summoner names to the leaderboard entries
    for entry in entries:
        try:
            entry["name"]=get_summoner_name_by_puuid(entry["puuid"])
        except Exception as e:
            entry["name"]="Unknown"
    

    
    leaderboard_data["entries"] = entries
    return jsonify(leaderboard_data)


# Example of the return data format:
# {
#     "tier": "CHALLENGER",
#     "leagueId": "8537a98d-bc4d-3d63-bd69-92c91d263a2b",
#     "queue": "RANKED_TFT",
#     "name": "Cassiopeia's Spellslingers",
#     "entries": [
#         {
#             "puuid": "GESWFxE8HcrR4_KfMCobYgOsmS4E9GT-4Kc7LAo9Oz7kQnLot6PGaKiVD4VseqNfHJQ5jgsp7ctliw",
#             "leaguePoints": 1954,
#             "rank": "I",
#             "wins": 285,
#             "losses": 126,
#             "veteran": true,
#             "inactive": false,
#             "freshBlood": false,
#             "hotStreak": false
#         },
#         {
#             "puuid": "K4ZWzd_V-DpEZhrtc2xbROAXisomaAxsVjBz0DopI6ZVWMWx5HJBIwwUcn5DDeD10coKzNMBB2ChLg",
#             "leaguePoints": 1704,
#             "rank": "I",
#             "wins": 292,
#             "losses": 144,
#             "veteran": true,
#             "inactive": false,
#             "freshBlood": false,
#             "hotStreak": true
#         }