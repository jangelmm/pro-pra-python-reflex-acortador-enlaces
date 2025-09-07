import reflex as rx
from datetime import datetime

class ShortenedURL(rx.Model, table=True):
    """Modelo para almacenar las URLs acortadas."""
    original_url: str
    short_code: str
    created_at: datetime = datetime.now()