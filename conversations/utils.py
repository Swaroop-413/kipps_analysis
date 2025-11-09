import re
from textblob import TextBlob
from .models import Analysis, Conversation

# Words or phrases for rule-based scoring
FALLBACK_PATTERNS = [r"\bI don't know\b", r"\bI am not sure\b", r"\bsorry\b"]
EMPATHY_PHRASES = ["sorry", "understand", "help", "happy", "glad"]
RESOLUTION_PATTERNS = [r"\bshipped\b", r"\bdelivered\b",
                       r"\bresolved\b", r"\bcompleted\b", r"\brefund\b"]
ORDER_ID_PATTERN = r"\b\d{4,}\b"  # any 4+ digit number


def count_fallbacks(text):
    count = 0
    text = text.lower()
    for p in FALLBACK_PATTERNS:
        count += len(re.findall(p, text))
    return count


def compute_sentiment(text):
    blob = TextBlob(text)
    return float((blob.sentiment.polarity + 1.0) / 2.0)  # scale -1..1 → 0..1


def analyze_conversation(conversation: Conversation):
    """Analyze a single conversation deterministically (no randomness)."""
    messages = conversation.messages.all()
    full_text = " ".join([m.message for m in messages])

    sentiment = compute_sentiment(full_text)
    fallback_count = sum(count_fallbacks(m.message) for m in messages)

    # clarity (based on average message length)
    lens = [len(m.message.split()) for m in messages]
    avg_len = sum(lens) / len(lens) if lens else 0
    clarity = 1 - abs(avg_len - 15) / 30 if avg_len else 0.2
    clarity = max(0, min(clarity, 1))

    # relevance (has order id)
    relevance = 1.0 if re.search(ORDER_ID_PATTERN, full_text) else 0.5

    # accuracy/completeness (has resolution keywords)
    resolution = any(re.search("|".join(RESOLUTION_PATTERNS),
                     m.message.lower()) for m in messages)
    accuracy = 0.8 if resolution else 0.4
    completeness = 1.0 if resolution else 0.35

    # empathy (AI messages with empathy words)
    ai_texts = " ".join([m.message.lower()
                        for m in messages if m.sender == "ai"])
    empathy_hits = sum(1 for e in EMPATHY_PHRASES if e in ai_texts)
    empathy = min(1.0, empathy_hits / 3.0)

    # escalation if negative sentiment and not resolved
    escalation_needed = sentiment < 0.35 and not resolution

    # overall_score: weighted average
    overall_score = (
        0.15 * clarity
        + 0.15 * relevance
        + 0.15 * accuracy
        + 0.15 * completeness
        + 0.10 * empathy
        + 0.20 * sentiment
        - 0.05 * fallback_count
    )
    overall_score = max(0, min(1, overall_score))

    return {
        "clarity": round(clarity, 3),
        "relevance": round(relevance, 3),
        "accuracy": round(accuracy, 3),
        "completeness": round(completeness, 3),
        "empathy": round(empathy, 3),
        "sentiment": round(sentiment, 3),
        "fallback_count": fallback_count,
        "resolution": resolution,
        "escalation_needed": escalation_needed,
        "response_time": 0.0,
        "overall_score": round(overall_score, 3),
    }
