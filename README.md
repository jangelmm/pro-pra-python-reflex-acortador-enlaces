# 1. Inicializa la base de datos. Ahora funcionará.
reflex db init

# 2. Crea la migración (sin el mensaje).
reflex db makemigrations

# 3. Aplica la migración.
reflex db migrate

# 4. Ejecuta la aplicación.
reflex run