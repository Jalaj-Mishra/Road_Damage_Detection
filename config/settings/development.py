# config/settings/development.py
import dj_database_url
from decouple import config

from .base import *

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# PostgreSQL
DATABASES = {
    "default": dj_database_url.parse(
        config("DATABASE_URL"),
        conn_max_age=60,
        conn_health_checks=True,
    )
}


CORS_ALLOW_ALL_ORIGINS = True
