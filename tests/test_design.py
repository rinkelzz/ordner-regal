"""0.6: aufgeräumte Oberfläche – Linien-Icons statt Emoji, ruhigere Schrift, matte Ordnerfarben."""
import re
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app
from tests.test_regal import login, nas, setup_shelf  # noqa: F401  (Fixture)

STATIC = Path(__file__).resolve().parent.parent / "app" / "static"
# Emoji/Piktogramme, die früher als Icons dienten (Pfeile → in Texten bleiben erlaubt)
EMOJI = re.compile("[\U0001F000-\U0001FFFF☀-➿⬀-⯿⏩-⏺️＋✕✎]")


def test_no_emoji_icons_in_ui():
    for name in ("index.html", "app.js", "regal.js", "eingang.js", "fristen.js"):
        text = (STATIC / name).read_text(encoding="utf-8")
        hits = [m.group(0) for m in EMOJI.finditer(text)]
        assert not hits, f"{name}: {hits[:5]}"


def test_icon_set_and_type_rules():
    js = (STATIC / "app.js").read_text(encoding="utf-8")
    used = set(re.findall(r'data-ic="(\w+)"', "".join((STATIC / n).read_text(encoding="utf-8")
                                                       for n in ("index.html", "app.js", "regal.js", "eingang.js", "fristen.js"))))
    defined = set(re.findall(r"^  (\w+): '", js, re.M))
    assert used and used <= defined, used - defined
    css = (STATIC / "app.css").read_text(encoding="utf-8")
    assert "uppercase" not in css
    assert set(re.findall(r"font-weight:\s*(\d+)", css)) <= {"400", "500", "600"}


def test_new_binder_gets_matte_default_color(nas):  # noqa: F811
    with TestClient(app, client=("192.168.1.10", 1)) as c:
        login(c)
        board = setup_shelf(c)[0]["boards"][0]["id"]
        b = c.post("/api/v1/binders", json={"board_id": board, "title": "Neu"}).json()
        assert b["color"] == "#3f6a9a"
    # ältere, kräftige Farben werden beim Anzeigen auf die matten Töne umgesetzt
    js = (STATIC / "regal.js").read_text(encoding="utf-8")
    assert '"#2b6cb0": "#3f6a9a"' in js and "function binderColor" in js
