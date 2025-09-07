# acortador_enlaces/pages/index.py
import reflex as rx
from ..state import LinkState
from ..components.layout import navbar
from ..components.link_card import link_card

def index_page() -> rx.Component:
    """Página principal de la aplicación."""
    return rx.box(
        navbar(),
        rx.center(
            rx.container(
                rx.vstack(
                    rx.heading("Acorta tus enlaces, al instante", size="8", text_align="center", margin_top="2em"),
                    rx.text("Una herramienta simple, rápida y elegante para tus URLs.", text_align="center", color_scheme="gray"),
                    rx.hstack(
                        rx.input(
                            placeholder="Pega tu URL aquí...",
                            value=LinkState.original_url,
                            on_change=LinkState.set_original_url,
                            size="3",
                            width="70%",
                        ),
                        rx.button(
                            "Acortar URL",
                            on_click=LinkState.shorten_url,
                            size="3",
                            width="30%",
                        ),
                        width="100%",
                        margin_y="2em",
                    ),
                    rx.cond(
                        LinkState.error_message != "",
                        rx.callout.root(
                            rx.callout.icon(rx.icon(tag="triangle_alert")),
                            rx.callout.text(LinkState.error_message),
                            color_scheme="red",
                            role="alert",
                        ),
                    ),
                    rx.cond(
                        LinkState.last_short_url != "",
                        # Se cambió rx.alert por rx.callout.root
                        rx.callout.root(
                            rx.callout.icon(rx.icon(tag="check_circle")),
                            rx.callout.text(
                                rx.hstack(
                                    rx.text("¡Enlace Generado! Tu URL corta es: "),
                                    rx.link(LinkState.last_short_url, href=LinkState.last_short_url, is_external=True),
                                    rx.spacer(),
                                    rx.button(
                                        rx.icon("copy"),
                                        on_click=rx.set_clipboard(LinkState.last_short_url),
                                        variant="soft"
                                    )
                                )
                            ),
                            color_scheme="green",
                        ),
                    ),
                    rx.divider(margin_y="2em"),
                    rx.heading("Historial de Enlaces", size="6"),
                    rx.vstack(
                        rx.foreach(
                            LinkState.all_links,
                            lambda link: link_card(link, LinkState.router.page.host)
                        ),
                        spacing="4",
                        width="100%",
                        margin_top="1em"
                    ),
                    width="100%",
                    align="center",
                ),
                max_width="800px",
                padding_x="1em"
            ),
        ),
    )