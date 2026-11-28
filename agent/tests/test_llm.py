from pr_review_agent.llm import fingerprint

def test_fingerprint_ignores_key_order():
    a = {"model": "x", "max_tokens": 10}
    b = {"max_tokens":10, "model": "x"}
    assert fingerprint(a) == fingerprint(b)

def test_fingerprint_changes_with_content():
    assert fingerprint({"model": "x"}) != fingerprint({"model": "y"})