from textblob import TextBlob
import re

def analyze_reviews(reviews):
    analyzed = []
    fake_count = 0
    real_count = 0

    for review in reviews:
        # Har review check karo
        fake_score = 0
        reasons = []

        # Check 1 - Review bahut chota hai?
        if len(review["text"].split()) < 5:
            fake_score += 30
            reasons.append("Review bahut chota hai")

        # Check 2 - Sirf capital letters?
        if review["text"].isupper():
            fake_score += 20
            reasons.append("Sab capital letters hai")

        # Check 3 - Zyada exclamation marks?
        if review["text"].count("!") > 3:
            fake_score += 20
            reasons.append("Zyada exclamation marks hai")

        # Check 4 - Repetitive words?
        words = review["text"].lower().split()
        unique_words = set(words)
        if len(words) > 0:
            repeat_ratio = len(unique_words) / len(words)
            if repeat_ratio < 0.5:
                fake_score += 25
                reasons.append("Bahut repetitive words hai")

        # Check 5 - Rating vs Sentiment mismatch?
        sentiment = TextBlob(review["text"]).sentiment.polarity
        if review["rating"] >= 4 and sentiment < 0:
            fake_score += 25
            reasons.append("Rating aur review match nahi karte")
        elif review["rating"] <= 2 and sentiment > 0:
            fake_score += 25
            reasons.append("Rating aur review match nahi karte")

        # Check 6 - Verified purchase nahi hai?
        if not review["verified"]:
            fake_score += 15
            reasons.append("Verified purchase nahi hai")

        # Check 7 - Generic words hai?
        generic_words = ["best", "amazing", "excellent", "superb", "perfect",
                        "awesome", "outstanding", "fantastic", "brilliant"]
        generic_count = sum(1 for word in words if word in generic_words)
        if generic_count >= 3:
            fake_score += 20
            reasons.append("Bahut generic words hai")

        # Final Decision
        is_fake = fake_score >= 50

        if is_fake:
            fake_count += 1
            label = "🔴 FAKE"
        else:
            real_count += 1
            label = "🟢 REAL"

        analyzed.append({
            "name": review["name"],
            "text": review["text"],
            "rating": review["rating"],
            "verified": review["verified"],
            "source": review["source"],
            "fake_score": fake_score,
            "label": label,
            "reasons": reasons
        })

    # Total Stats
    total = len(reviews)
    fake_percent = round((fake_count / total) * 100) if total > 0 else 0
    real_percent = round((real_count / total) * 100) if total > 0 else 0
    trust_score = round((real_count / total) * 10, 1) if total > 0 else 0

    return {
        "fake_count": fake_count,
        "real_count": real_count,
        "fake_percent": fake_percent,
        "real_percent": real_percent,
        "trust_score": trust_score,
        "reviews": analyzed
    }