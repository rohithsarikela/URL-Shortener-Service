from flask import Blueprint, request, jsonify, redirect, abort
from app.models import save_url_mapping, get_original_url, increment_clicks, get_stats
from app.utils import generate_short_code, is_valid_url

bp = Blueprint("routes", __name__)

@bp.route("/api/shorten", methods=["POST"])
def shorten_url():
    data = request.get_json()
    url = data.get("url")

    if not url or not is_valid_url(url):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_short_code()
    save_url_mapping(short_code, url)

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    })

@bp.route("/<short_code>", methods=["GET"])
def redirect_url(short_code):
    entry = get_original_url(short_code)
    if not entry:
        abort(404)

    increment_clicks(short_code)
    return redirect(entry["url"])

@bp.route("/api/stats/<short_code>", methods=["GET"])
def get_url_stats(short_code):
    entry = get_stats(short_code)
    if not entry:
        abort(404)

    return jsonify({
        "url": entry["url"],
        "clicks": entry["clicks"],
        "created_at": entry["created_at"]
    })