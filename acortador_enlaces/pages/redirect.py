import reflex as rx
from ..state import RedirectState

@rx.page(route="/r/[short_code]", on_load=RedirectState.on_load)
def redirect_page() -> rx.Component:
    """Página que maneja la redirección. Muestra un spinner mientras carga."""
    return rx.center(
        rx.vstack(
            rx.spinner(size="3"),
            rx.text("Redirigiendo..."),
        ),
        height="100vh",
    )