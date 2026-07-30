"""Recipe & Nutrition Finder - Flask backend.

Serves the frontend and proxies the Spoonacular API so the key stays
server-side and never reaches the browser.
"""

import os
import requests
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

SPOONACULAR_API_KEY = os.getenv("SPOONACULAR_API_KEY")
SPOONACULAR_BASE_URL = "https://api.spoonacular.com"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/health")
def health():
    # Confirms the server is up and whether the key loaded.
    return jsonify({
        "status": "ok",
        "api_key_loaded": bool(SPOONACULAR_API_KEY),
    })


@app.route("/api/search")
def search():
    if not SPOONACULAR_API_KEY:
        return jsonify({"error": "Server API key is not configured."}), 500

    query = request.args.get("q", "").strip()
    diet = request.args.get("diet", "").strip()
    max_calories = request.args.get("maxCalories", "").strip()
    sort = request.args.get("sort", "").strip()

    if not query:
        return jsonify({"error": "Please enter a search term."}), 400

    params = {
        "apiKey": SPOONACULAR_API_KEY,
        "query": query,
        "number": 12,
        "addRecipeNutrition": True,
    }
    if diet:
        params["diet"] = diet
    if max_calories:
        params["maxCalories"] = max_calories
    if sort:
        params["sort"] = sort

    try:
        response = requests.get(
            f"{SPOONACULAR_BASE_URL}/recipes/complexSearch",
            params=params,
            timeout=10,
        )
    except requests.exceptions.RequestException:
        return jsonify({"error": "Could not reach the recipe service. Try again."}), 503

    # Spoonacular returns 402 when the daily point quota is exceeded.
    if response.status_code == 402:
        return jsonify({"error": "Daily API limit reached. Try again tomorrow."}), 429

    if response.status_code != 200:
        return jsonify({"error": "The recipe service returned an error."}), 502

    data = response.json()
    results = data.get("results", [])

    recipes = []
    for item in results:
        nutrition = _extract_nutrition(item)
        recipes.append({
            "id": item.get("id"),
            "title": item.get("title"),
            "image": item.get("image"),
            "readyInMinutes": item.get("readyInMinutes"),
            "servings": item.get("servings"),
            "calories": nutrition.get("calories"),
            "protein": nutrition.get("protein"),
            "carbs": nutrition.get("carbs"),
            "fat": nutrition.get("fat"),
        })

    return jsonify({"results": recipes})


def _extract_nutrition(item):
    # Pull calories/protein/carbs/fat out of Spoonacular's nested nutrition data.
    wanted = {"Calories": "calories", "Protein": "protein",
              "Carbohydrates": "carbs", "Fat": "fat"}
    out = {v: None for v in wanted.values()}

    nutrients = item.get("nutrition", {}).get("nutrients", [])
    for nutrient in nutrients:
        name = nutrient.get("name")
        if name in wanted:
            amount = nutrient.get("amount")
            unit = nutrient.get("unit", "")
            out[wanted[name]] = f"{round(amount)} {unit}".strip() if amount is not None else None

    return out


if __name__ == "__main__":
    # Local dev server; production uses gunicorn on Web01/Web02.
    app.run(host="0.0.0.0", port=5000, debug=True)