import reflex as rx
from .pages.index import index_page
from .pages.redirect import redirect_page

# Configuración del tema para un look profesional
app = rx.App(
    theme=rx.theme(
        appearance="dark",
        has_background=True,
        radius="medium",
        accent_color="blue",
    )
)

# Añade las páginas a la aplicación
app.add_page(index_page, route="/", title="Acortador de Enlaces")
app.add_page(redirect_page) # La ruta ya está definida en el decorador