import hashlib

from veritriage.text_norm import normalize_text
import pytest

def test_mix_case():
    assert normalize_text("  HeLLo WoRLD  ") == "hello world"

def test_clean_lowercase():
    assert normalize_text("fraud") == "fraud"

def test_empty_whitespace():
    assert normalize_text("") == ""
    assert normalize_text("   \t\n  ") == ""

def test_non_str_raises():
    for bad in (None, 123, ["hello"]):
        with pytest.raises(TypeError):
            normalize_text(bad)

def test_internal_whitespace_collapse():
    assert normalize_text("  card   \t blocked\nnow ") == "card blocked now"

def test_lookalike():
    assert normalize_text("card\u200b blocked") == "card blocked"
    assert hashlib.sha256(normalize_text("card\u200b blocked").encode("utf-8")).hexdigest() == hashlib.sha256(normalize_text("Ｃａｒｄ   blocked").encode("utf-8")).hexdigest()