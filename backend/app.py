from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "service": "TuneTogether"
    })

@app.route("/recommend")
def recommend():
    video_id = request.args.get("videoId", "")

    if not video_id:
        return jsonify({"error": "videoId required"}), 400

    return jsonify({
        "videoId": video_id,
        "recommendations": [],
        "status": "ready"
    })
