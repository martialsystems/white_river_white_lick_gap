# Copyright (c) 2026 Martial Systems LLC

from pathlib import Path

from wlkgap.claims import scan_text
from wlkgap.config import QUESTION, WHITE_LICK_ID, WHITE_LICK_NAME

REPO = Path(__file__).resolve().parents[1]


def test_readme_opens_with_the_question() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    body = "\n".join(text.splitlines()[1:]).lstrip()
    assert body.startswith(QUESTION)
    assert WHITE_LICK_ID in text
    assert WHITE_LICK_NAME in text
    assert "03353670" in text
    assert "03352500" in text
    assert "03351000" in text
    assert "03353500" in text
    assert "03354000" in text
    assert "fa2e315" in text
    assert "5c7607f" in text
    assert "8e4fdca" in text
    assert "962d503" in text
    assert "ea1c0e1" in text
    assert "58859be" in text
    assert "00060" in text
    assert "The fixture is not the result" in text
    assert "1,447" in text
    assert "1,607" in text
    assert "1,795" in text
    assert "700" in text
    assert "gist.github.com/martialsystems/66b896b0" in text
    assert "explains Centerton" not in text
    assert "03353670 is the White Lick feature" not in text
    assert scan_text(text) == []
    assert "—" not in text
    assert "What it is not" not in text
