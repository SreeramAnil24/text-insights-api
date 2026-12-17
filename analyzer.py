# analyzer.py
from collections import Counter

def word_count(text: str) -> int:
    # Return how many words are in the text.
    # Hint: str.split() splits on whitespace.
    return len(text.split())

STOPWORDS = {"i","am","the", "a", "an", "and", "is", "to", "of", "in", "it"}

def top_keywords(text: str, n: int = 5) -> list[str]:
    words = [w.lower() for w in text.split() if w.lower() not in STOPWORDS]
    counts = Counter(words)
    return [word for word, _ in counts.most_common(n)]

POSITIVE = {"good", "great", "love", "happy"}
NEGATIVE = {"bad", "awful", "hate", "sad"}

def sentiment(text: str) -> str:
    words = [w.lower() for w in text.split()]
    score = sum(1 for w in words if w in POSITIVE) - sum(1 for w in words if w in NEGATIVE)
    if score > 0:
        return "positive"
    if score < 0:
        return "negative"
    return "neutral"

