# NBA 2024-25 — Rendimiento por jugador y partido
- URL pública: https://analisis-temporadas-nba-1.onrender.com
- Repositorio: https://github.com/Phillipbyte/Analisis-temporadas-NBA
- Correr: `docker build -t mi-app . && docker run --rm -p 8765:8765 --env-file .env mi-app` y abrir http://localhost:8765
- Datos: NBA Daily Leaders 2024-25 (28.265 filas, una por jugador y partido; sin nombres: jugador_id). Fuente: Kaggle / NBA Stats (licencia CC0 / datos públicos deportivos).
- Variables: `NOMBRE_APP`, `CLAVE_ADMIN` (se configuran en Render; copie `.env.example` como `.env` para correrla local)
