def normalize_text(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("text must be str")
    return text.strip().lower()