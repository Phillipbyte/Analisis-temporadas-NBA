# NBA 2024-25 — Rendimiento por jugador y partido (Cloud Computing)
- URL pública: **[COMPLETAR: URL de Render]**
- Repositorio: **[COMPLETAR: enlace de GitHub]**
- Correr: `docker build -t mi-app . && docker run --rm -p 8765:8765 --env-file .env mi-app` y abrir http://localhost:8765
- Datos: **[COMPLETAR: enlace de descarga de NBA Daily Leaders 2024-25]** · Licencia: **[COMPLETAR]**. Cada fila es un jugador en un partido (28.265 filas, del 22/10/2024 al 22/06/2025). El original traía el **nombre** de cada jugador; se reemplazó por un número (`jugador_id`) antes de subir `datos/nba_partidos.csv`.
- Variables: `NOMBRE_APP`, `CLAVE_ADMIN` (se configuran en Render; copie `.env.example` como `.env` para correrla local)
