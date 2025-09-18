from flask import Blueprint, jsonify, request
from dotenv import load_dotenv
import os
import requests

load_dotenv()
riot_api_key = os.getenv("riot_api_key")

summ_bp = Blueprint('summoner', __name__)

@summ_bp.route("/summoner/name", methods=["GET"])
def get_summoner_name_by_puuid():
    # Placeholder data; replace with actual summoner logic
    ## returns
    # {
    # "puuid": "bWwVyIOg-eXD9usA1imbq_ULk6E3NBc3Ql9BFyNYSsQ_HRadN-Zb9exoa5Kn9W02fLawSnDs1Kt1dg",
    # "gameName": "teefus",
    # "tagLine": "2828"
    puuid = request.args.get("puuid")
    api_url = "https://asia.api.riotgames.com/riot/account/v1/accounts/by-puuid/" + puuid
    header = {"X-Riot-Token": riot_api_key}
    #Use requests to get the summoner data from the Riot API and request for reading incoming http request args
    response = requests.get(api_url, headers=header)
    summoner_data = response.json()
    summoner_name = summoner_data["gameName"]

    return (summoner_name)


@summ_bp.route("/summoner/puuid", methods=["GET"])
def get_summoner_puuid_by_name():
    summoner_name = request.args.get("summoner_name")
    tag_line = request.args.get("tag_line")
    api_url = f"https://asia.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{summoner_name}/{tag_line}"
    header = {"X-Riot-Token": riot_api_key}
    response = requests.get(api_url, headers=header)
    summoner_data = response.json()
    puuid = summoner_data["puuid"]

    return (puuid)

