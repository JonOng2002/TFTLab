from flask import Blueprint, jsonify
from dotenv import load_dotenv
import os
import requests

load_dotenv()
riot_api_key = os.getenv("riot_api_key")

summ_bp = Blueprint('summoner', __name__)

@summ_bp.route("/summoner/name", methods=["GET"])
def get_summoner_name_by_puuid(puuid):
    # Placeholder data; replace with actual summoner logic
    ## returns
    # {
    # "puuid": "bWwVyIOg-eXD9usA1imbq_ULk6E3NBc3Ql9BFyNYSsQ_HRadN-Zb9exoa5Kn9W02fLawSnDs1Kt1dg",
    # "gameName": "teefus",
    # "tagLine": "2828"

    api_url = "https://asia.api.riotgames.com/riot/account/v1/accounts/by-puuid/" + puuid
    header = {"X-Riot-Token": riot_api_key}
    response = requests.get(api_url, headers=header)
    summoner_data = response.json()
    summoner_name = summoner_data["gameName"]

    return (summoner_name)

