from .base import *  # noqa: F401, F403
from .base import BASE_DIR, _env_bool

DEBUG = True
ALLOWED_HOSTS = ["127.0.0.1", "localhost", "*"]
ALLOW_DEV_PASSWORD_LOGIN = _env_bool("ALLOW_DEV_PASSWORD_LOGIN", True)

# 开发降级：SQLite + LocMemCache，零外部数据库依赖即可跑通全链路
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "mysite-dev-cache",
    }
}

CORS_ALLOWED_ORIGINS = [
    "http://127.0.0.1:5173",
    "http://localhost:5173",
]
CORS_ALLOW_CREDENTIALS = True
CSRF_TRUSTED_ORIGINS = [
    "http://127.0.0.1:5173",
    "http://localhost:5173",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
]
