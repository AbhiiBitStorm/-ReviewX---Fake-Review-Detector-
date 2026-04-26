from flask import Flask, request, jsonify
from flask_cors import CORS
from scraper import scrape_reviews
from analyzer import analyze_reviews

app = Flask(__name__)
CORS(app)

# Home Route
@app.route("/")
def home():
    return {"message": "Fake Review Detector API is Running! 🔥"}

# Main Route - Detect Fake Reviews
@app.route("/analyze", methods=["POST"])
def detect():
    try:
        data = request.get_json()
        url = data.get("url")

        # URL check
        if not url:
            return jsonify({"error": "URL daal bhai!"}), 400

        # Step 1 - Reviews scrape kar
        reviews = scrape_reviews(url)

        if not reviews:
            return jsonify({"error": "Koi review nahi mila!"}), 404

        # Step 2 - Reviews analyze kar
        result = analyze_reviews(reviews)

        # Step 3 - Result bhej
        return jsonify({
            "total_reviews": len(reviews),
            "fake_count": result["fake_count"],
            "real_count": result["real_count"],
            "fake_percent": result["fake_percent"],
            "trust_score": result["trust_score"],
            "reviews": result["reviews"]
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Server Start
if __name__ == "__main__":
    app.run(debug=True, port=5000)