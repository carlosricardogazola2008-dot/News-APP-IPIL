from flask import Blueprint, request, jsonify
import requests

news_routes = Blueprint("news", __name__)

API_KEY = "ebc1850fc0be4a9aa2bea3f2828497df"


@news_routes.route("/news", methods=["GET"])
def get_news():
    try:
        category = request.args.get("category", "technology")

        url = "https://newsapi.org/v2/top-headlines"

        params = {
            "category": category,
            "apiKey": API_KEY,
            "pageSize": 20,
            "country": "us"
        }

        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if data.get("status") != "ok":
            return jsonify({"error": data.get("message", "API error")}), 400

        articles = []

        for item in data.get("articles", []):
            articles.append({
                "title": item.get("title"),
                "description": item.get("description"),
                "url": item.get("url"),
                "image": item.get("urlToImage")
            })

        return jsonify(articles)

    except Exception as e:
        return jsonify({"error": str(e)}), 500