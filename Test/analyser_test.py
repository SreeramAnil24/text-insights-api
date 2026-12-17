from analyzer import word_count
from analyzer import top_keywords, sentiment

def test_counts_words():
    assert word_count("hello big world") == 3

def test_empty_string():
    assert word_count("") == 0

def test_top_keywords():
    assert top_keywords("the cat and the dog and the bird", n=2) == ["cat", "dog"]

def test_sentiment():
    assert sentiment("I love this, it is great")
    assert sentiment("bad and sad")