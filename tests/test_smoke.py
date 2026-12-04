from veritriage.text_norm import normalize_text

def test_basic():
    assert normalize_text("  HeLLo   ") == "hello"