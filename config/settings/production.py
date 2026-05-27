# config/settings/production.py
import dj_database_url

from .base import *

DEBUG = False
ALLOWED_HOSTS = config(
    "ALLOWED_HOSTS", cast=lambda v: [s.strip() for s in v.split(",")]
)

DATABASES = {"default": dj_database_url.parse(config("DATABASE_URL"))}

# CORS_ALLOWED_ORIGINS = [
#     "https://yourdomain.com",
# ]
