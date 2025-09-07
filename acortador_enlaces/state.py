# acortador_enlaces/state.py
import reflex as rx
import secrets
from typing import List
from .models import ShortenedURL

class LinkState(rx.State):
    """Estado para la lógica de acortar enlaces."""
    original_url: str = ""
    last_short_url: str = ""
    error_message: str = ""
    
    # --- AÑADE ESTE MÉTODO ---
    def set_original_url(self, url: str):
        self.original_url = url
    # -------------------------

    @rx.var
    def all_links(self) -> List[ShortenedURL]:
        """Obtiene todos los enlaces de la base de datos, ordenados por fecha."""
        with rx.session() as session:
            # CORRECCIÓN: session.exec es más moderno que session.query
            return session.exec(ShortenedURL.select().order_by(ShortenedURL.id.desc())).all()

    def shorten_url(self):
        # ... el resto del archivo sigue igual ...
        if not self.original_url.strip() or not (self.original_url.startswith("http://") or self.original_url.startswith("https://")):
            self.error_message = "Por favor, introduce una URL válida (http:// o https://)."
            return

        self.error_message = ""
        short_code = secrets.token_urlsafe(5)

        with rx.session() as session:
            new_link = ShortenedURL(
                original_url=self.original_url,
                short_code=short_code,
            )
            session.add(new_link)
            session.commit()
        
        self.last_short_url = f"{self.router.page.host}/r/{short_code}"
        self.original_url = ""

class RedirectState(rx.State):
    """Estado para manejar la redirección."""
    def on_load(self):
        """Redirige a la URL original al cargar la página."""
        short_code = self.router.page.params.get("short_code")
        if not short_code:
            return rx.redirect("/")

        with rx.session() as session:
            # CORRECCIÓN: session.exec es más moderno que session.query
            link = session.exec(ShortenedURL.select().where(ShortenedURL.short_code == short_code)).first()
            if link:
                return rx.redirect(link.original_url, external=True)
            else:
                return rx.redirect("/")