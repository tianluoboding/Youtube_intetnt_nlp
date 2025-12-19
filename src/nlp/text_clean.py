"""Text cleaning utilities for YouTube comments."""
import re

MIN_COMMENT_LENGTH = 4
FILLER_WORDS = {"hi", "first", "nice", "lol", "lmao", "hey", "hello"}

def clean_text(text: str) -> str:
    """Clean comment text while preserving emojis."""
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'http\S+|www\.\S+', '', text)
    text = re.sub(r'&[a-z]+;', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def is_noise(text: str) -> bool:
    """Check if comment is noise."""
    if not text or len(text) < MIN_COMMENT_LENGTH:
        return True
    words = set(re.findall(r'[a-z]+', text.lower()))
    if words and words.issubset(FILLER_WORDS):
        return True
    actual_words = re.findall(r'[a-z]{2,}', text.lower())
    if len(actual_words) < 1:
        return True
    return False
