import re

# URL Valid hai ya nahi
def is_valid_url(url):
    pattern = re.compile(
        r'^https?://'
        r'(www\.)?'
        r'(amazon\.(in|com)|flipkart\.com|meesho\.com)'
        r'/.*$'
    )
    return bool(pattern.match(url))


# Platform detect karo
def get_platform(url):
    if "amazon" in url:
        return "Amazon"
    elif "flipkart" in url:
        return "Flipkart"
    elif "meesho" in url:
        return "Meesho"
    else:
        return "Unknown"


# Text clean karo
def clean_text(text):
    text = re.sub(r'<[^>]+>', '', text)       # HTML tags hatao
    text = re.sub(r'http\S+', '', text)        # Links hatao
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text) # Special chars hatao
    text = text.strip()                         # Extra spaces hatao
    return text


# Trust Score ka level
def get_trust_level(score):
    if score >= 8:
        return "🟢 Bahut Accha - Trust Karo"
    elif score >= 6:
        return "🟡 Theek Hai - Dhyan Se Dekho"
    elif score >= 4:
        return "🟠 Risky - Bahut Fake Reviews"
    else:
        return "🔴 Danger - Mat Lo Ye Product"


# Review Summary banao
def get_summary(result):
    return {
        "total": result["fake_count"] + result["real_count"],
        "fake": result["fake_count"],
        "real": result["real_count"],
        "fake_percent": result["fake_percent"],
        "trust_score": result["trust_score"],
        "trust_level": get_trust_level(result["trust_score"])
    }