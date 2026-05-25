"""Configuration settings for Naipy."""

# API Base URLs
NAVER_API_BASE_URL = "https://openapi.naver.com/v1/"

# Default sample keys (for demonstration purposes)
# Users should provide their own keys from https://developers.naver.com
DEFAULT_CLIENT_ID = "p7aYK48ehm6TqdhTt_yv"
DEFAULT_CLIENT_SECRET = "UJAqwrxSfQ"

# Timeouts (in seconds)
REQUEST_TIMEOUT = 10.0

# Common headers
COMMON_HEADERS = {
    "Content-Type": "application/x-www-form-urlencoded",
}

# API Endpoints
SEARCH_ENDPOINT = "search"
PAPAGO_ENDPOINT = "papago"

# Search API types
SEARCH_TYPES = [
    "image",
    "blog",
    "book",
    "encyc",
    "cafearticle",
    "kin",
    "webkr",
    "shop",
    "doc",
]

# Papago API types
PAPAGO_TYPES = ["detectLangs", "n2mt"]
