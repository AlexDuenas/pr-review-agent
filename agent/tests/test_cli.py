from pr_review_agent.cli import read_diff


def test_read_diff(tmp_path):
    p = tmp_path / "x.diff"
    p.write_text("+a\n-b\n")
    assert read_diff(str(p)) == "+a\n-b\n"
