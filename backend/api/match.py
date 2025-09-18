from flask import Blueprint, jsonify, request
from dotenv import load_dotenv
import os
import requests
import time
import datetime

load_dotenv()
riot_api_key = os.getenv("riot_api_key")

match_bp = Blueprint('match', __name__)

@match_bp.route("/match/listmatches", methods=["GET"])
def get_match_list_by_puuid():
    puuid = request.args.get("puuid")
    current_time = int(time.time())  # Current time
    two_weeks_ago = datetime.datetime.now() - datetime.timedelta(weeks=2).replace(hour=0, minute=0, second=0, microsecond=0) # 2 weeks ago at midnight
    start_time = int(two_weeks_ago.timestamp())
    api_url = f"https://sea.api.riotgames.com/tft/match/v1/matches/by-puuid/{puuid}/ids?start=0&endTime={current_time}&startTime={start_time}&count=20"
    header = {"X-Riot-Token": riot_api_key}
    response = requests.get(api_url, headers=header)
    match_list = response.json()
    print(match_list)
    return jsonify(match_list)

# Example of the return data format from riot api:
# Example return format for /match/listmatches
# {
#   "metadata": {
#     "data_version": "5",
#     "match_id": "SG2_1234567890",
#     "participants": [
#       "GESWFxE8HcrR4_KfMCobYgOsmS4E9GT-4Kc7LAo9Oz7kQnLot6PGaKiVD4VseqNfHJQ5jgsp7ctliw",
#       "K4ZWzd_V-DpEZhrtc2xbROAXisomaAxsVjBz0DopI6ZVWMWx5HJBIwwUcn5DDeD10coKzNMBB2ChLg",
#       "... more PUUIDs ..."
#     ]
#   },
#   "info": {
#     "game_datetime": 1716123456,  # epoch time
#     "game_length": 2124,          # seconds
#     "queue_id": 1100,
#     "tft_set_number": 15,
#     "participants": [
#       {
#         "puuid": "GESWFxE8HcrR4_KfMCobYgOsmS4E9GT-4Kc7LAo9Oz7kQnLot6PGaKiVD4VseqNfHJQ5jgsp7ctliw",
#         "placement": 1,
#         "last_round": 36,
#         "level": 9,
#         "gold_left": 12,
#         "traits": [
#           {
#             "name": "TFT15_Bruiser",
#             "num_units": 4,
#             "style": 3,
#             "tier_current": 3,
#             "tier_total": 3
#           },
#           {
#             "name": "TFT15_Wild",
#             "num_units": 2,
#             "style": 2,
#             "tier_current": 2,
#             "tier_total": 2
#           }
#         ],
#         "units": [
#           {
#             "character_id": "TFT15_Gnar",
#             "itemNames": [
#               "TFT_Item_Bloodthirster",
#               "TFT_Item_GargoyleStoneplate",
#               "TFT_Item_RedBuff"
#             ],
#             "name": "",
#             "rarity": 2,
#             "tier": 3
#           },
#           {
#             "character_id": "TFT15_Jayce",
#             "itemNames": [
#               "TFT_Item_JeweledGauntlet",
#               "TFT_Item_SpearOfShojin"
#             ],
#             "name": "",
#             "rarity": 4,
#             "tier": 2
#           }
#         ]
#       },
#       # ... more participants (total 8) ...
#     ]
#   }
# }


