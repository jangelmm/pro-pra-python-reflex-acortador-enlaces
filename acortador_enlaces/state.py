import reflex as rx
import secrets
from typing import List
from .models import ShortenedURL

class LinkState(rx.State):
    """Estado para la lógica de acortar enlaces."""
    original_url: str = ""
    last_short_url: str = ""
    error_message: str = ""
    
    def set_original_url(self, url: str):
        self.original_url = url

    @rx.var
    def all_links(self) -> List[ShortenedURL]:
        """Obtiene todos los enlaces de la base de datos, ordenados por fecha."""
        with rx.session() as session:
            return session.exec(ShortenedURL.select().order_by(ShortenedURL.id.desc())).all()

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
        
        # CORRECCIÓN: Se usa self.router.url.origin en lugar de self.router.page.host
        self.last_short_url = f"{self.router.url.origin}/r/{short_code}"
        self.original_url = "" # Limpia el input

class RedirectState(rx.State):
    """Estado para manejar la redirección."""
    def on_load(self):
        """Redirige a la URL original al cargar la página."""
        short_code = self.router.page.params.get("short_code")
        if not short_code:
            return rx.redirect("/")

        with rx.session() as session:
            link = session.exec(ShortenedURL.select().where(ShortenedURL.short_code == short_code)).first()
            if link:
                # CORRECCIÓN: Se eliminó el argumento 'external=True'
                return rx.redirect(link.original_url)
            else:
                return rx.redirect("/")