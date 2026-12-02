import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


def _load_dotenv(env_path: Path) -> None:
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


_load_dotenv(BASE_DIR / ".env")


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.environ.get(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _env_list(name: str, default: list[str]) -> list[str]:
    raw = os.environ.get(name)
    if not raw:
        return default
    return [item.strip() for item in raw.split(",") if item.strip()]


SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY",
    "dev-only-insecure-secret-key-change-before-production",
)
DEBUG = _env_bool("DJANGO_DEBUG", False)
ALLOWED_HOSTS = _env_list("DJANGO_ALLOWED_HOSTS", ["127.0.0.1", "localhost"])

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sites",
    # CORS
    "corsheaders",
    # Auth / OAuth
    "allauth",
    "allauth.account",
    "allauth.socialaccount",
    "allauth.socialaccount.providers.google",
    # Project apps
    "apps.accounts",
    "apps.accounts.providers.linuxdo",
    "apps.articles",
    "apps.albums",
    "apps.skills",
    "apps.signals",
    "apps.integrations",
]

SITE_ID = int(os.environ.get("DJANGO_SITE_ID", "1"))

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "allauth.account.middleware.AccountMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "apps.accounts.context_processors.oauth_settings",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.ModelBackend",
    "allauth.account.auth_backends.AuthenticationBackend",
]

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "zh-hans"
TIME_ZONE = "Asia/Shanghai"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ==================== 严格单人站主登录策略 ====================
ACCOUNT_ADAPTER = "apps.accounts.adapters.OwnerOnlyAccountAdapter"
SOCIALACCOUNT_ADAPTER = "apps.accounts.adapters.OwnerOnlySocialAccountAdapter"

# 禁止普通注册、禁止邮箱自动匹配/自动建号
ACCOUNT_EMAIL_VERIFICATION = "none"
SOCIALACCOUNT_AUTO_SIGNUP = False
SOCIALACCOUNT_EMAIL_AUTHENTICATION = False
SOCIALACCOUNT_EMAIL_AUTHENTICATION_AUTO_CONNECT = False
SOCIALACCOUNT_STORE_TOKENS = False
SOCIALACCOUNT_LOGIN_ON_GET = False

LOGIN_URL = "/admin/login/"
LOGIN_REDIRECT_URL = "/admin/"
LOGOUT_REDIRECT_URL = "/admin/login/"

ALLOW_DEV_PASSWORD_LOGIN = _env_bool("ALLOW_DEV_PASSWORD_LOGIN", False)
OWNER_GOOGLE_EMAIL = os.environ.get("OWNER_GOOGLE_EMAIL", "").strip().lower()

SOCIALACCOUNT_PROVIDERS: dict = {
    "google": {
        "SCOPE": ["openid", "profile", "email"],
        "AUTH_PARAMS": {"access_type": "online"},
        "OAUTH_PKCE_ENABLED": True,
    },
    "linuxdo": {
        "AUTHORIZE_URL": os.environ.get(
            "LINUXDO_AUTHORIZE_URL",
            "https://connect.linux.do/oauth2/authorize",
        ),
        "TOKEN_URL": os.environ.get(
            "LINUXDO_TOKEN_URL",
            "https://connect.linux.do/oauth2/token",
        ),
        "USERINFO_URL": os.environ.get(
            "LINUXDO_USERINFO_URL",
            "https://connect.linux.do/api/user",
        ),
        "SCOPE": ["user"],
    },
}

_google_id = os.environ.get("GOOGLE_CLIENT_ID", "").strip()
_google_secret = os.environ.get("GOOGLE_CLIENT_SECRET", "").strip()
if _google_id and _google_secret:
    SOCIALACCOUNT_PROVIDERS["google"]["APPS"] = [
        {
            "client_id": _google_id,
            "secret": _google_secret,
            "key": "",
        }
    ]

_linuxdo_id = os.environ.get("LINUXDO_CLIENT_ID", "").strip()
_linuxdo_secret = os.environ.get("LINUXDO_CLIENT_SECRET", "").strip()
if _linuxdo_id and _linuxdo_secret:
    SOCIALACCOUNT_PROVIDERS["linuxdo"]["APPS"] = [
        {
            "client_id": _linuxdo_id,
            "secret": _linuxdo_secret,
            "key": "",
        }
    ]

# ==================== 外部集成配置 ====================
GITHUB_USERNAME = os.environ.get("GITHUB_USERNAME", "").strip()
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
SIGNALS_RATE_LIMIT_SECONDS = int(os.environ.get("SIGNALS_RATE_LIMIT_SECONDS", "60"))
