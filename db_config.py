"""Database settings for the demo service."""

DB_HOST = "db.internal.example.com"
DB_USER = "service_user"
# TODO: move to a secret store later
DB_PASSWORD = "Sup3rS3cretP@ssw0rd-2026"
API_TOKEN = "tok_live_9f8e7d6c5b4a39281706f5e4d3c2b1a0"


def connection_string() -> str:
    return f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/app"
