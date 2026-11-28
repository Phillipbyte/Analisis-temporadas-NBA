import os
import solara
from logica import cargar, filtrar_registros, listar_equipos, resumen_rendimiento

NOMBRE = os.environ.get("NOMBRE_APP", "NBA 2024-25 — Rendimiento por jugador y partido")
CLAVE_ADMIN = os.environ.get("CLAVE_ADMIN", "")

NECESIDAD = (
    "**¿Para quién es?** Para entrenadores, analistas y aficionados que siguen la temporada 2024-25 de la NBA.  \n"
    "**¿Qué resuelve?** Permite consultar el rendimiento de los jugadores en cada partido (puntos, rebotes, "
    "asistencias, minutos) filtrando por equipo y por rival o fecha."
)

FUENTE = (
    "**Fuente de datos abiertos:** NBA Daily Leaders 2024-25 (estadísticas por jugador y partido, 22/10/2024 a 22/06/2025) · "
    "**Licencia y enlace:** ver el README del repositorio. Los jugadores se muestran sin nombre (solo un número de identificación)."
)

datos = cargar()
equipos = listar_equipos(datos)

equipo_sel = solara.reactive("Todos")
busqueda_txt = solara.reactive("")
clave = solara.reactive("")


@solara.component
def Page():
    solara.Markdown(f"# {NOMBRE}\n\n{NECESIDAD}")

    with solara.Row():
        solara.Select(label="Equipo", value=equipo_sel, values=equipos)
        solara.InputText(
            label="Buscar rival o fecha (ej. BOS o 2025-01)",
            value=busqueda_txt,
            continuous_update=True,
        )

    filtrados = filtrar_registros(datos, equipo_sel.value, busqueda_txt.value)
    stats = resumen_rendimiento(filtrados)

    solara.Markdown(
        f"**Registros jugador-partido:** {stats['registros']} · "
        f"**Equipos:** {stats['equipos']} · "
        f"**Partidos (equipo-partido):** {stats['partidos']} · "
        f"**Puntos promedio por jugador:** {stats['puntos_promedio']}"
    )

    if len(filtrados) == 0:
        solara.Warning("Ningún registro cumple los filtros. Cambie el equipo o la búsqueda.")
    else:
        columnas_publicas = ["Date", "Tm", "Opp", "Result", "MP", "PTS", "TRB", "AST"]
        solara.DataFrame(filtrados[columnas_publicas], items_per_page=15)

    solara.Markdown("---")
    solara.InputText("Clave de auditoría (ver todas las columnas)", value=clave, password=True)
    if CLAVE_ADMIN and clave.value == CLAVE_ADMIN:
        solara.Success("Acceso de auditoría habilitado: mostrando todas las columnas del archivo.")
        solara.DataFrame(filtrados, items_per_page=15)

    solara.Markdown(f"---\n{FUENTE}")
