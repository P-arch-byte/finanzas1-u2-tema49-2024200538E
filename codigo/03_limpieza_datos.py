# Nombres y apellidos: PIERO MARLON YUPANQUI MARTINEZ
# Código de matrícula: 2024200538E
# Tema 49 (Unidad II): Evaluación de la inversión pública en la región Junín: ejecución y rentabilidad social
# Fecha de extracción: 2026-11-28
"""Limpieza y unión de las fuentes: MEF Seguimiento (CUI + año), MEF Detalle (CUI), BCRP y Banco Mundial (año).
Genera datos_procesados_<código>.csv y su hash SHA-256."""
import hashlib
from datetime import datetime
from pathlib import Path
import numpy as np
import pandas as pd

# ---------- PARÁMETROS CONGELADOS ----------
COD = "2024200538E"
FECHA_INICIO, FECHA_CORTE = "2019-01-01", "2025-12-31"
ANIO_INI, ANIO_FIN = int(FECHA_INICIO[:4]), int(FECHA_CORTE[:4])
ANIO_BASE = 2025            # año base del deflactor: soles constantes de 2025
UMBRAL_ATIPICO = 150.0      # avance (%) por encima del cual se marca como atípico (no se elimina)

# ---------- RUTAS RELATIVAS ----------
RAIZ = Path(__file__).resolve().parents[1]
CRUDOS, PROC, SALIDAS = RAIZ / "datos_crudos", RAIZ / "datos_procesados", RAIZ / "salidas"
for d in (PROC, SALIDAS):
    d.mkdir(parents=True, exist_ok=True)
LOG = RAIZ / "log_ejecucion.txt"

def log(msg):
    """Imprime y guarda en log_ejecucion.txt con fecha y hora."""
    linea = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(linea)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linea + "\n")

def num(s):
    """Convierte a número; lo que no se pueda convertir queda como faltante (NaN)."""
    return pd.to_numeric(s, errors="coerce")

def limpiar_seguimiento():
    """MEF Seguimiento-PI -> una fila por proyecto (CUI) y año, sumando las fuentes de financiamiento."""
    seg = pd.read_csv(CRUDOS / f"datos_crudos_{COD}_mef_seguimiento.csv", dtype=str)
    seg.columns = seg.columns.str.strip()
    seg["cui"] = seg["PRODUCTO_PROYECTO"].str.strip()          # código del proyecto (llave con el Detalle)
    seg["anio"] = num(seg["ANO_EJE"]).astype("Int64")
    n0 = len(seg)
    seg = seg[seg["anio"].between(ANIO_INI, ANIO_FIN) & seg["cui"].notna()].copy()
    log(f"Seguimiento: {n0} filas crudas -> {len(seg)} dentro de {ANIO_INI}-{ANIO_FIN}")
    montos = {"COSTO_ACTUAL": "costo_actual", "MONTO_PIA": "pia", "MONTO_PIM": "pim",
              "MONTO_DEVENGADO_ANO_EJE": "devengado", "MONTO_EJECUCION_TOTAL": "ejecucion_acumulada"}
    for orig, nuevo in montos.items():
        seg[nuevo] = num(seg[orig])
        log(f"  {orig}: {int(seg[nuevo].isna().sum())} faltantes")
    for c in ("pia", "pim", "devengado"):          # sin registro de gasto en el año = 0
        seg[c] = seg[c].fillna(0)
    varia = int(seg.groupby(["cui", "anio"])["costo_actual"].nunique().gt(1).sum())
    log(f"  Grupos CUI-año donde el costo varía entre filas: {varia} (se toma el máximo)")
    agg = seg.groupby(["cui", "anio"], as_index=False).agg(
        nombre_proyecto=("PRODUCTO_PROYECTO_NOMBRE", "first"),
        nivel_gobierno=("NIVEL_GOBIERNO_NOMBRE", "first"),
        sector=("SECTOR_NOMBRE", "first"),
        funcion=("FUNCION_NOMBRE", "first"),
        ejecutora=("EJECUTORA_NOMBRE", "first"),
        n_fuentes_financ=("FUENTE_FINANCIAMIENTO", "nunique"),
        costo_actual=("costo_actual", "max"),
        pia=("pia", "sum"), pim=("pim", "sum"), devengado=("devengado", "sum"),
        ejecucion_acumulada=("ejecucion_acumulada", "sum"))
    log(f"Seguimiento agregado: {len(agg)} filas CUI-año | {agg['cui'].nunique()} proyectos")
    return agg

def limpiar_detalle():
    """MEF Detalle de inversiones -> una fila por CUI (foto actual: avance físico, estado, beneficiarios)."""
    det = pd.read_csv(CRUDOS / f"datos_crudos_{COD}_mef_detalle.csv", dtype=str)
    det.columns = det.columns.str.replace("\ufeff", "", regex=False).str.replace('"', "", regex=False).str.strip()
    cols = ["CODIGO_UNICO", "ESTADO", "SITUACION", "TIPO_INVERSION", "DES_TIPOLOGIA", "MONTO_VIABLE",
            "AVANCE_FISICO", "AVANCE_EJECUCION", "NUM_HABITANTES_BENEF", "PROVINCIA", "DISTRITO", "UBIGEO",
            "ANIO_PROCESO", "COSTO_ACTUALIZADO", "DEVEN_ACUMUL_ANIO_ANT", "DEV_ANIO_ACTUAL"]
    faltan = [c for c in cols if c not in det.columns]
    if faltan:
        raise SystemExit(f"Columnas ausentes en el Detalle: {faltan}")
    det = det[cols].copy()
    det["cui"] = det["CODIGO_UNICO"].str.strip()
    det["ANIO_PROCESO"] = num(det["ANIO_PROCESO"])
    antes = len(det)
    det = det.sort_values("ANIO_PROCESO").drop_duplicates("cui", keep="last")
    log(f"Detalle: {antes} filas -> {len(det)} inversiones únicas ({antes - len(det)} duplicados eliminados)")
    for c in ("MONTO_VIABLE", "AVANCE_FISICO", "AVANCE_EJECUCION", "NUM_HABITANTES_BENEF",
              "COSTO_ACTUALIZADO", "DEVEN_ACUMUL_ANIO_ANT", "DEV_ANIO_ACTUAL"):
        det[c] = num(det[c])
    # Avance financiero medido en la misma foto del Detalle que el avance físico:
    # (devengado acumulado hasta el año anterior + devengado del año actual) / costo actualizado
    dev_acum = det["DEVEN_ACUMUL_ANIO_ANT"].fillna(0) + det["DEV_ANIO_ACTUAL"].fillna(0)
    det["avance_fin_det_pct"] = np.where(det["COSTO_ACTUALIZADO"] > 0, dev_acum / det["COSTO_ACTUALIZADO"] * 100, np.nan)
    det = det.rename(columns={"ESTADO": "estado", "SITUACION": "situacion", "TIPO_INVERSION": "tipo_inversion",
                              "DES_TIPOLOGIA": "tipologia", "MONTO_VIABLE": "monto_viable",
                              "AVANCE_FISICO": "avance_fisico_pct", "AVANCE_EJECUCION": "avance_ejecucion_det_pct",
                              "NUM_HABITANTES_BENEF": "habitantes_beneficiarios", "PROVINCIA": "provincia",
                              "DISTRITO": "distrito", "UBIGEO": "ubigeo"})
    det["en_detalle"] = True
    return det.drop(columns=["CODIGO_UNICO", "ANIO_PROCESO", "COSTO_ACTUALIZADO", "DEVEN_ACUMUL_ANIO_ANT", "DEV_ANIO_ACTUAL"])

def preparar_ipc():
    """BCRP: IPC mensual (variación %) -> índice encadenado, inflación anual y factor deflactor (base ANIO_BASE)."""
    ipc = pd.read_csv(CRUDOS / f"datos_crudos_{COD}_bcrp_ipc.csv", dtype=str)
    ipc["anio"] = ipc["periodo"].str[-4:].astype(int)
    ipc["var"] = num(ipc["valor"])
    if ipc["var"].isna().any() or (ipc.groupby("anio").size() != 12).any():
        raise SystemExit("La serie del BCRP tiene meses faltantes; no se puede deflactar")
    ipc["indice"] = 100 * np.cumprod(1 + ipc["var"] / 100)
    anual = ipc.groupby("anio").agg(
        ipc_indice=("indice", "mean"),
        inflacion_anual_pct=("var", lambda v: (np.prod(1 + v / 100) - 1) * 100)).reset_index()
    base = anual.loc[anual["anio"] == ANIO_BASE, "ipc_indice"].iloc[0]
    anual["factor_deflactor"] = base / anual["ipc_indice"]
    return anual

def preparar_pbi():
    """Banco Mundial: crecimiento anual del PBI de Perú."""
    bm = pd.read_csv(CRUDOS / f"datos_crudos_{COD}_bancomundial_pbi.csv")
    bm["anio"] = bm["anio"].astype(int)
    return bm.rename(columns={"valor": "crecimiento_pbi_pct"})[["anio", "crecimiento_pbi_pct"]]

def main():
    log(f"INICIO 03_limpieza_datos | {FECHA_INICIO} a {FECHA_CORTE}")
    df = limpiar_seguimiento()
    df["anio"] = df["anio"].astype(int)
    df = df.merge(preparar_ipc(), on="anio", how="left")                 # llave: año
    df = df.merge(preparar_pbi(), on="anio", how="left")                 # llave: año
    df = df.merge(limpiar_detalle(), on="cui", how="left")               # llave: CUI
    df["en_detalle"] = df["en_detalle"].eq(True)
    # Variables derivadas
    df["avance_pim_pct"] = np.where(df["pim"] > 0, df["devengado"] / df["pim"] * 100, np.nan)
    df["avance_costo_pct"] = np.where(df["costo_actual"] > 0, df["ejecucion_acumulada"] / df["costo_actual"] * 100, np.nan)
    df["pim_real"] = df["pim"] * df["factor_deflactor"]
    df["devengado_real"] = df["devengado"] * df["factor_deflactor"]
    df["con_presupuesto"] = df["pim"] > 0
    df["atipico_avance"] = (df["avance_pim_pct"] > UMBRAL_ATIPICO) | (df["avance_costo_pct"] > UMBRAL_ATIPICO)
    log(f"Valores atípicos marcados (avance > {UMBRAL_ATIPICO}%): {int(df['atipico_avance'].sum())}")
    df = df.sort_values(["cui", "anio"]).reset_index(drop=True)
    assert not df.duplicated(["cui", "anio"]).any(), "Hay duplicados CUI-año"
    salida = PROC / f"datos_procesados_{COD}.csv"
    df.to_csv(salida, index=False, encoding="utf-8")
    h = hashlib.sha256(salida.read_bytes()).hexdigest()
    (SALIDAS / "hash_datos_procesados.txt").write_text(f"{h}  {salida.name}\n", encoding="utf-8")
    log(f"datos_procesados: {len(df)} filas x {len(df.columns)} columnas | proyectos={df['cui'].nunique()} | SHA256={h}")
    log(f"Con datos del Detalle: {int(df['en_detalle'].sum())} filas | con avance físico: {int(df['avance_fisico_pct'].notna().sum())}")
    assert len(df) >= 1000 and len(df.columns) >= 6, "No se cumplen los mínimos de la consigna"
    log("FIN 03_limpieza_datos")

if __name__ == "__main__":
    main()
