import reflex as rx

def navbar() -> rx.Component:
    """Una barra de navegación profesional."""
    return rx.box(
        rx.hstack(
            rx.hstack(
                rx.image(src="/favicon.ico", width="2.25em", height="auto"),
                rx.heading("Acortador de Enlaces", size="7", weight="bold"),
                align_items="center",
            ),
            justify="between",
            align_items="center",
            width="100%",
        ),
        bg=rx.color("accent", 3),
        padding="1em",
        width="100%",
        position="sticky",
        top="0",
        z_index="10",
    )