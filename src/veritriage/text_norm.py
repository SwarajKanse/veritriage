import re
import unicodedata

def normalize_text(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("text must be str")
    text = unicodedata.normalize("NFKC", text)
    text = text.translate(str.maketrans("","", "\u200b\u200c\u200d\ufeff"))
    return re.sub(r"\s+", " ", text).strip().lower()