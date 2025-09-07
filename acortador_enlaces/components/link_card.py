import reflex as rx
from ..models import ShortenedURL

def link_card(link: ShortenedURL, base_url: str) -> rx.Component:
    """Una tarjeta para mostrar un enlace acortado en el historial."""
    short_url = f"{base_url}/r/{link.short_code}"
    return rx.card(
        rx.vstack(
            rx.hstack(
                rx.icon("link", size=18, color_scheme="gray"),
                rx.text(
                    link.original_url,
                    weight="bold",
                    overflow="hidden",
                    text_overflow="ellipsis",
                    white_space="nowrap",
                    max_width="400px"
                ),
                justify="start",
                width="100%",
            ),
            rx.divider(),
            rx.hstack(
                rx.link(short_url, href=short_url, is_external=True, color_scheme="blue"),
                rx.spacer(),
                rx.button(
                    rx.icon("copy", size=16),
                    "Copiar",
                    on_click=rx.set_clipboard(short_url),
                    variant="soft",
                ),
                justify="between",
                align="center",
                width="100%",
            ),
            spacing="3",
        ),
        width="100%",
    )