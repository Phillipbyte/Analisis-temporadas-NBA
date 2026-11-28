from pathlib import Path
import pandas as pd

RUTA_DATOS = Path(__file__).parent / "datos" / "nba_partidos.csv"


def cargar() -> pd.DataFrame:
    # Cada fila es un jugador en un partido; Loc vale "@" si el equipo jugó de visitante.
    return pd.read_csv(RUTA_DATOS, dtype={"Loc": str}, keep_default_na=False, na_values=[""]).fillna({"Loc": ""})


def listar_equipos(df: pd.DataFrame) -> list[str]:
    return ["Todos"] + sorted(df["Tm"].dropna().unique().tolist())


def filtrar_registros(df: pd.DataFrame, equipo: str = "Todos", busqueda: str = "") -> pd.DataFrame:
    resultado = df
    if equipo and equipo != "Todos":
        resultado = resultado[resultado["Tm"] == equipo]
    texto = busqueda.strip().upper()
    if texto:
        en_rival = resultado["Opp"].str.upper().str.contains(texto, na=False)
        en_fecha = resultado["Date"].str.contains(texto, na=False)
        resultado = resultado[en_rival | en_fecha]
    return resultado


def resumen_rendimiento(df_filtrado: pd.DataFrame) -> dict[str, float]:
    partidos = df_filtrado[["Date", "Tm"]].drop_duplicates()
    return {
        "registros": int(len(df_filtrado)),
        "equipos": int(df_filtrado["Tm"].nunique()),
        "partidos": int(len(partidos)),
        "puntos_promedio": round(float(df_filtrado["PTS"].mean()), 1) if len(df_filtrado) else 0.0,
    }
