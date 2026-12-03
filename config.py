import os
from decimal import Decimal
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _ids(value: str) -> set[int]:
    return {int(x) for x in value.replace(" ", "").split(",") if x}


BOT_TOKEN = os.getenv("BOT_TOKEN", "")
ADMIN_IDS = _ids(os.getenv("ADMIN_IDS", "") or "7309945816,8813683639,8492251668,6401798917,6103268316")
CHAT_GROUP_ID = int(os.getenv("CHAT_GROUP_ID", "") or -1005786030703)
JOIN_LOG_CHAT_ID = int(os.getenv("JOIN_LOG_CHAT_ID", "") or -1004422716732)
ESCROW_GROUP_LIST = [
    int(x) for x in (os.getenv("ESCROW_GROUP_IDS", "") or "-1005962952025").replace(" ", "").split(",") if x
]
ESCROW_GROUP_IDS = set(ESCROW_GROUP_LIST)
ALLOWED_GROUP_IDS = ESCROW_GROUP_IDS | {CHAT_GROUP_ID}
DEAL_ID_PREFIX = "HS"
DEAL_ID_START = int(os.getenv("DEAL_ID_START", "") or 78820)
DB_PATH = BASE_DIR / os.getenv("DB_FILE", "escrow.db")

BIO_TAG = "@usdtsyndicatee"
# Per escrow group (in ESCROW_GROUP_IDS order; extra groups reuse the last rule): no fee when both bios have BIO_TAG; otherwise
# a fee per person up to the amount cap, and a flat total fee above it.
FEE_RULES = [
    {"per_person": Decimal("0.30"), "cap": Decimal("1500"), "over_cap_total": Decimal("0.30")},
]
GROUP_FEE_RULES = {g: FEE_RULES[min(i, len(FEE_RULES) - 1)] for i, g in enumerate(ESCROW_GROUP_LIST)}

API_ID = int(os.getenv("API_ID", "0") or 0)
API_HASH = os.getenv("API_HASH", "")
USERBOT_SESSION = str(BASE_DIR / os.getenv("USERBOT_SESSION", "userbot_session"))
