from flask import Flask, jsonify, request
from ytmusicapi import YTMusic
import re
app = Flask(__name__)
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "https://vj639390-boop.github.io"
    return response

@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "service": "TuneTogether"
    })

@app.route("/recommend")
def recommend():
    video_id = request.args.get("videoId", "")

    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
        return jsonify({"error": "Invalid videoId"}), 400

    try:
        yt = YTMusic()
        radio = yt.get_watch_playlist(
            videoId=video_id,
            radio=True,
            limit=20
        )

        recommendations = []
        seen = {video_id}

        for song in radio.get("tracks", []):
            song_id = song.get("videoId")

            if not song_id or song_id in seen:
                continue

            seen.add(song_id)

            recommendations.append({
                "videoId": song_id,
                "title": song.get("title", ""),
                "artist": ", ".join(
                    a.get("name", "")
                    for a in (song.get("artists") or [])
                )
            })

        return jsonify({
            "status": "success",
            "videoId": video_id,
            "recommendations": recommendations
        })

    except Exception:
        app.logger.exception("Recommendation failed")
        return jsonify({
            "status": "error",
            "error": "Recommendation service unavailable"
        }), 502
