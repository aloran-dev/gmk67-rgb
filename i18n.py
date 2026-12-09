import gettext
from pathlib import Path

LOCALE_DIR = Path(__file__).resolve().parent / "locale"

t = gettext.translation(
    "gmk67",
    localedir=str(LOCALE_DIR),
    fallback=True
)

_ = t.gettext
