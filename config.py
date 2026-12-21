import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

AUTH_FILE = str(BASE_DIR / "authorized_users.json")
HISTORY_FILE = str(BASE_DIR / "history.json")
PENDING_CODES_FILE = str(BASE_DIR / "pending_codes.json")
GROUP_HISTORY_FILE = str(BASE_DIR / "group_history.json")
GROUP_AUTH_FILE = str(BASE_DIR / "group_auth.json")
GROUP_THREAD_FILE = str(BASE_DIR / "group_threads.json")
SETTINGS_FILE = str(BASE_DIR / "group_settings.json")
BLACKLIST_FILE = str(BASE_DIR / "blacklist.json")
SPAM_VOTES_FILE = str(BASE_DIR / "spam_votes.json")
SEARCH_APPROVALS_FILE = str(BASE_DIR / "search_approvals.json")
FILE_APPROVALS_FILE = str(BASE_DIR / "file_approvals.json")
RATE_LIMIT_CACHE_FILE = str(BASE_DIR / "rate_limit_cache.json")

SPAM_VOTE_REQUIRED = int(os.getenv("SPAM_VOTE_REQUIRED", "3"))
SPAM_VOTE_EXPIRY_SECONDS = int(os.getenv("SPAM_VOTE_EXPIRY_SECONDS", str(8 * 3600)))
GLOBAL_LIMIT_CACHE_SECONDS = int(os.getenv("GLOBAL_LIMIT_CACHE_SECONDS", str(24 * 3600)))

SEARXNG_URL = os.getenv("SEARXNG_URL", "http://127.0.0.1:8080")
SEARXNG_MAX_RESULTS = int(os.getenv("SEARXNG_MAX_RESULTS", "6"))
SEARXNG_CACHE_TTL_SECONDS = int(os.getenv("SEARXNG_CACHE_TTL_SECONDS", "900"))

# Seiteninhalte der Top-Suchergebnisse laden und als Kontext an das LLM geben
WEB_FETCH_ENABLED = (
    os.getenv("WEB_FETCH_ENABLED", "true").lower() in ("1", "true", "yes", "on")
)
WEB_FETCH_MAX_PAGES = int(os.getenv("WEB_FETCH_MAX_PAGES", "3"))
WEB_FETCH_MAX_CHARS = int(os.getenv("WEB_FETCH_MAX_CHARS", "2500"))
WEB_FETCH_CONNECT_TIMEOUT = float(os.getenv("WEB_FETCH_CONNECT_TIMEOUT", "4"))
WEB_FETCH_TIMEOUT = float(os.getenv("WEB_FETCH_TIMEOUT", "8"))
WEB_FETCH_MAX_BYTES = int(os.getenv("WEB_FETCH_MAX_BYTES", "1500000"))
WEB_FETCH_USER_AGENT = os.getenv(
    "WEB_FETCH_USER_AGENT",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/124.0 Safari/537.36 LinuxMintBot/1.0",
)
WEB_PAGE_CACHE_TTL_SECONDS = int(os.getenv("WEB_PAGE_CACHE_TTL_SECONDS", "900"))
WEB_FETCH_ALLOW_PRIVATE_IPS = (
    os.getenv("WEB_FETCH_ALLOW_PRIVATE_IPS", "false").lower() in ("1", "true", "yes", "on")
)
WEB_SEARCH_APPROVAL_EXPIRY_SECONDS = int(
    os.getenv("WEB_SEARCH_APPROVAL_EXPIRY_SECONDS", str(8 * 3600))
)

# Datei-/Bild-Uploads mit Admin-Freigabe und OCR
FILE_APPROVAL_EXPIRY_SECONDS = int(
    os.getenv("FILE_APPROVAL_EXPIRY_SECONDS", str(8 * 3600))
)
FILE_TEXT_MAX_BYTES = int(os.getenv("FILE_TEXT_MAX_BYTES", str(1024 * 1024)))
FILE_IMAGE_MAX_BYTES = int(os.getenv("FILE_IMAGE_MAX_BYTES", str(10 * 1024 * 1024)))
FILE_IMAGE_MAX_PIXELS = int(os.getenv("FILE_IMAGE_MAX_PIXELS", str(25_000_000)))
FILE_IMAGE_MAX_SIDE = int(os.getenv("FILE_IMAGE_MAX_SIDE", "10000"))
FILE_MAX_CONTEXT_CHARS = int(os.getenv("FILE_MAX_CONTEXT_CHARS", "8000"))
FILE_MAX_EXTRACTED_CHARS = int(os.getenv("FILE_MAX_EXTRACTED_CHARS", "50000"))
UPLOAD_RATE_WINDOW_SECONDS = int(os.getenv("UPLOAD_RATE_WINDOW_SECONDS", "600"))
UPLOAD_RATE_MAX = int(os.getenv("UPLOAD_RATE_MAX", "5"))
UPLOAD_MAX_PENDING_PER_USER = int(os.getenv("UPLOAD_MAX_PENDING_PER_USER", "5"))
OCR_LANG = os.getenv("OCR_LANG", "deu+eng")
OCR_TIMEOUT_SECONDS = int(os.getenv("OCR_TIMEOUT_SECONDS", "45"))
TESSERACT_BIN = os.getenv("TESSERACT_BIN", "tesseract")
OLLAMA_KEEP_ALIVE = os.getenv("OLLAMA_KEEP_ALIVE", "30m")

OPENROUTER_FALLBACK_MODELS = [
    item.strip()
    for item in os.getenv(
        "OPENROUTER_FALLBACK_MODELS",
        "google/gemma-4-31b-it:free,google/gemma-4-26b-a4b-it:free,nvidia/nemotron-3-ultra-550b-a55b:free,baidu/ernie-5.5-flash-preview:free,nvidia/nemotron-3.5-lightning:free,openrouter/free",
    ).split(",")
    if item.strip()
]

GROQ_FREE_TOKEN_LIMIT = int(os.getenv("GROQ_FREE_TOKEN_LIMIT", "7500"))

# Provider-Keys getrennt halten; niemals einen Key zwischen Diensten teilen.
PROVIDERS = {
    "openrouter": {
        "name": "OpenRouter (Gemma 4 / Free)",
        "role_label": "Gemma 4 (OpenRouter)",
        "base_url": os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
        "model": os.getenv("OPENROUTER_MODEL", "google/gemma-4-31b-it:free"),
        "models": OPENROUTER_FALLBACK_MODELS,
        "api_key": os.getenv("OPENROUTER_API_KEY", ""),
        "context_window": int(os.getenv("OPENROUTER_CONTEXT_WINDOW", "32768")),
    },
    "groq": {
        "name": "Groq (Qwen 3.8)",
        "role_label": "Qwen",
        "base_url": os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1"),
        "model": os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b"),
        "api_key": os.getenv("GROQ_API_KEY", ""),
        "context_window": int(os.getenv("GROQ_CONTEXT_WINDOW", "32768")),
    },
    "ollama_local": {
        "name": "Ollama Lokal (Gemma 4)",
        "role_label": "Gemma 4 Lokal",
        "base_url": os.getenv("OLLAMA_LOCAL_BASE_URL", "http://192.168.122.1:11434/v1"),
        "model": os.getenv("OLLAMA_LOCAL_MODEL", "gemma4:e2b"),
        "api_key": os.getenv("OLLAMA_LOCAL_API_KEY", ""),
        "context_window": int(os.getenv("OLLAMA_LOCAL_CONTEXT_WINDOW", "16384")),
    },
    "gemini": {
        "name": "Gemini (Google AI)",
        "role_label": "Gemini 3.1 Flash Lite",
        "base_url": "https://generativelanguage.googleapis.com/v1beta",
        "model": os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite"),
        "api_key": os.getenv("GEMINI_API_KEY", ""),
        "context_window": int(os.getenv("GEMINI_CONTEXT_WINDOW", "32768")),
    },
}

# Primärer Anbieter und Reihenfolge für automatische Fehler-Fallbacks.
PRIMARY_PROVIDER = os.getenv("LLM_PROVIDER", "gemini")
FALLBACK_ORDER = [
    item.strip()
    for item in os.getenv(
        "LLM_FALLBACK_ORDER",
        "groq,ollama_local",
    ).split(",")
    if item.strip()
]

# Rollenbasierte Provider für Gemini ("Bla Bla" / Koordination über Gemini) und Qwen ("Code" über Groq)
CHAT_PROVIDER = os.getenv("CHAT_PROVIDER", "gemini")
CODE_PROVIDER = os.getenv("CODE_PROVIDER", "groq")
REVIEW_PROVIDER = os.getenv("REVIEW_PROVIDER", "gemini")
# Dedizierter Provider für Web-Suche (unabhängig vom Chat-Provider)
SEARCH_PROVIDER = os.getenv("SEARCH_PROVIDER", "openrouter")

CONNECT_TIMEOUT = float(os.getenv("LLM_CONNECT_TIMEOUT", "10"))
READ_TIMEOUT = float(os.getenv("LLM_READ_TIMEOUT", "180"))
OPENROUTER_BATCH_TIMEOUT = float(os.getenv("OPENROUTER_BATCH_TIMEOUT", "60"))
OPENROUTER_ROUTER_TIMEOUT = float(os.getenv("OPENROUTER_ROUTER_TIMEOUT", "25"))
OPENROUTER_TRANSIENT_COOLDOWN_SECONDS = int(
    os.getenv("OPENROUTER_TRANSIENT_COOLDOWN_SECONDS", "600")
)

MAX_PRIVATE_HISTORY = int(os.getenv("MAX_PRIVATE_HISTORY", "100"))
MAX_GROUP_HISTORY = int(os.getenv("MAX_GROUP_HISTORY", "250"))

# Geschichte/SSD schonen:
# - HISTORY_SPLIT_ENABLED: bestehendes history.json/group_history.json werden beim Start
#   einmal in eine kleine Indexdatei + je Chat eine einzelne JSON-Datei migriert.
# - HISTORY_RAM_MODE: Änderungen bleiben im RAM; Flush alle HISTORY_FLUSH_INTERVAL_SECONDS.
# - HISTORY_COMPACT_AFTER_MESSAGES: Datei erst ab dieser Nachrichtenanzahl trimmen.
HISTORY_SPLIT_ENABLED = os.getenv("HISTORY_SPLIT_ENABLED", "true").lower() in ("1", "true", "yes", "on")
HISTORY_RAM_MODE = os.getenv("HISTORY_RAM_MODE", "true").lower() in ("1", "true", "yes", "on")
HISTORY_FLUSH_INTERVAL_SECONDS = max(60, int(os.getenv("HISTORY_FLUSH_INTERVAL_SECONDS", "3600")))
HISTORY_COMPACT_AFTER_MESSAGES = max(50, int(os.getenv("HISTORY_COMPACT_AFTER_MESSAGES", "500")))
HISTORY_SPLIT_DIR = str(BASE_DIR / os.getenv("HISTORY_SPLIT_DIR", "history_data"))
PRIVATE_HISTORY_INDEX_FILE = str(BASE_DIR / os.getenv("PRIVATE_HISTORY_INDEX_FILE", "history_index.json"))
GROUP_HISTORY_INDEX_FILE = str(BASE_DIR / os.getenv("GROUP_HISTORY_INDEX_FILE", "group_history_index.json"))

# Open WebUI-artige Kontext-Kompression mit Prozent-Steuerung
DEFAULT_CONTEXT_WINDOW = int(os.getenv("DEFAULT_CONTEXT_WINDOW", "16000"))
DEFAULT_COMPRESSION_ENABLED = (
    os.getenv("DEFAULT_COMPRESSION_ENABLED", "true").lower() in ("1", "true", "yes", "on")
)
DEFAULT_COMPRESSION_THRESHOLD_PCT = int(
    os.getenv("DEFAULT_COMPRESSION_THRESHOLD_PCT", "75")
)
DEFAULT_COMPRESSION_KEEP_PCT = int(
    os.getenv("DEFAULT_COMPRESSION_KEEP_PCT", "25")
)
DEFAULT_PROTECTED_RECENT_TURNS = int(
    os.getenv("DEFAULT_PROTECTED_RECENT_TURNS", "6")
)
