"""Development environment settings."""

from .base import *


DEBUG = True

ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
]


# Development-specific settings

INTERNAL_IPS = [
    "127.0.0.1",
]
