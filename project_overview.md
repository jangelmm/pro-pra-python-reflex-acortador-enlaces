# Estructura del proyecto

```
acortador_enlaces
├── acortador_enlaces
│   ├── components
│   │   ├── __init__.py
│   │   ├── layout.py
│   │   └── link_card.py
│   ├── pages
│   │   ├── __init__.py
│   │   ├── index.py
│   │   └── redirect.py
│   ├── __init__.py
│   ├── acortador_enlaces.py
│   ├── models.py
│   └── state.py
├── .gitignore
├── project_overview.md
├── reflex.db
├── requirements.txt
├── rxconfig.py
└── script.py
```

## `.gitignore`

```text
assets/external/
.web
*.py[cod]
*.db
__pycache__/
.states
```

## `requirements.txt`

```text
reflex==0.8.9```

## `rxconfig.py`

```python
import reflex as rx

config = rx.Config(
    app_name="acortador_enlaces",
    db_url="sqlite:///reflex.db",
)
```

## `acortador_enlaces/__init__.py`

```python
```

## `acortador_enlaces/acortador_enlaces.py`

```python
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
app.add_page(redirect_page) # La ruta ya está definida en el decorador```

## `acortador_enlaces/models.py`

```python
import reflex as rx
from datetime import datetime

class ShortenedURL(rx.Model, table=True):
    """Modelo para almacenar las URLs acortadas."""
    original_url: str
    short_code: str
    created_at: datetime = datetime.now()```

## `acortador_enlaces/state.py`

```python
import reflex as rx
import secrets
from typing import List
from .models import ShortenedURL

class LinkState(rx.State):
    """Estado para la lógica de acortar enlaces."""
    original_url: str = ""
    last_short_url: str = ""
    error_message: str = ""

    @rx.var
    def all_links(self) -> List[ShortenedURL]:
        """Obtiene todos los enlaces de la base de datos, ordenados por fecha."""
        with rx.session() as session:
            return session.query(ShortenedURL).order_by(ShortenedURL.id.desc()).all()

    def shorten_url(self):
        """Maneja la lógica para crear un nuevo enlace acortado."""
        if not self.original_url.strip() or not (self.original_url.startswith("http://") or self.original_url.startswith("https://")):
            self.error_message = "Por favor, introduce una URL válida (http:// o https://)."
            return

        self.error_message = ""
        short_code = secrets.token_urlsafe(5) # Genera un código aleatorio y seguro

        with rx.session() as session:
            new_link = ShortenedURL(
                original_url=self.original_url,
                short_code=short_code,
            )
            session.add(new_link)
            session.commit()
        
        # Construye la URL completa para mostrarla al usuario
        self.last_short_url = f"{self.router.page.host}/r/{short_code}"
        self.original_url = "" # Limpia el input

class RedirectState(rx.State):
    """Estado para manejar la redirección."""
    def on_load(self):
        """Redirige a la URL original al cargar la página."""
        short_code = self.router.page.params.get("short_code")
        if not short_code:
            return rx.redirect("/")

        with rx.session() as session:
            link = session.query(ShortenedURL).filter(ShortenedURL.short_code == short_code).first()
            if link:
                return rx.redirect(link.original_url, external=True)
            else:
                return rx.redirect("/")```

## `acortador_enlaces/components/__init__.py`

```python
```

## `acortador_enlaces/components/layout.py`

```python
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
    )```

## `acortador_enlaces/components/link_card.py`

```python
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
    )```

## `acortador_enlaces/pages/__init__.py`

```python
```

## `acortador_enlaces/pages/index.py`

```python
import reflex as rx
from ..state import LinkState
from ..components.layout import navbar
from ..components.link_card import link_card

def index_page() -> rx.Component:
    """Página principal de la aplicación."""
    return rx.box(
        navbar(),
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
                    rx.callout(
                        LinkState.error_message,
                        icon="alert_triangle",
                        color_scheme="red",
                        role="alert",
                    ),
                ),
                rx.cond(
                    LinkState.last_short_url != "",
                    rx.alert(
                        rx.alert_dialog.title("¡Enlace Generado!"),
                        rx.alert_dialog.description(
                            rx.hstack(
                                rx.text("Tu URL corta es: "),
                                rx.link(LinkState.last_short_url, href=LinkState.last_short_url, is_external=True),
                                rx.spacer(),
                                rx.button(
                                    rx.icon("copy"),
                                    on_click=rx.set_clipboard(LinkState.last_short_url),
                                    variant="soft"
                                )
                            )
                        ),
                        variant="surface",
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
            ),
            max_width="800px",
            padding_x="1em"
        ),
    )```

## `acortador_enlaces/pages/redirect.py`

```python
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
    )```

