# Nombres y apellidos: PIERO MARLON YUPANQUI MARTINEZ
# Código de matrícula: 2024200538E
# Tema 49 (Unidad II): Evaluación de la inversión pública en la región Junín: ejecución y rentabilidad social
# Fecha de extracción: 2026-11-26
"""Vía descarga programática (numeral 2.4.3): el script solicita desde su URL oficial los CSV de
Datos Abiertos del MEF (Seguimiento de Proyectos de Inversión y Detalle de inversiones), deja los
originales intactos y los lee con código, filtrando proyectos ubicados en Junín."""
import hashlib, time
from datetime import datetime
from pathlib import Path
import pandas as pd
import requests

# ---------- PARÁMETROS CONGELADOS (numeral 2.4.5) ----------
COD_MATRICULA = "2024200538E"
FECHA_INICIO = "2019-01-01"
FECHA_CORTE = "2025-12-31"
ANIOS = list(range(int(FECHA_INICIO[:4]), int(FECHA_CORTE[:4]) + 1))
DEPARTAMENTO = ["JUNIN", "JUNÍN"]
BASE = "https://fs.datosabiertos.mef.gob.pe/datastorefiles/"
UA = {"User-Agent": "UNCP-Finanzas1-Estudiante/1.0 (uso academico; e_2024200538E@uncp.edu.pe)"}
PAUSA = 1.0                                   # pausa mínima entre solicitudes (numeral 2.4.8)

# ---------- RUTAS RELATIVAS ----------
RAIZ = Path(__file__).resolve().parents[1]
CRUDOS = RAIZ / "datos_crudos"
ORIGEN = CRUDOS / "fuente_original"           # archivos nacionales completos, sin editar
for d in (CRUDOS, ORIGEN):
    d.mkdir(parents=True, exist_ok=True)
LOG = RAIZ / "log_ejecucion.txt"

def log(msg):
    """Imprime y guarda en log_ejecucion.txt con fecha y hora."""
    linea = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(linea)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linea + "\n")

def revisar_robots():
    """Consulta robots.txt del portal y deja constancia en el log."""
    try:
        r = requests.get("https://fs.datosabiertos.mef.gob.pe/robots.txt", headers=UA, timeout=30)
        log(f"robots.txt -> HTTP {r.status_code} | {r.text[:200]!r}")
    except requests.RequestException as e:
        log(f"robots.txt no disponible: {e}")
    time.sleep(PAUSA)

def descargar(nombre):
    """Descarga el archivo oficial a datos_crudos/fuente_original (si no existe) y registra su SHA-256."""
    destino = ORIGEN / nombre
    if destino.exists() and destino.stat().st_size > 0:
        log(f"Ya existe {nombre}; se reutiliza")
    else:
        for intento in range(1, 4):
            try:
                r = requests.get(BASE + nombre, headers=UA, stream=True, timeout=(30, 300))
                log(f"GET {BASE + nombre} -> HTTP {r.status_code} | bytes={r.headers.get('Content-Length')}")
                if r.status_code != 200:
                    time.sleep(PAUSA)
                    raise RuntimeError(f"HTTP {r.status_code} en {nombre}")
                parcial = destino.with_suffix(".part")
                with open(parcial, "wb") as f:
                    for trozo in r.iter_content(1 << 20):
                        f.write(trozo)
                parcial.rename(destino)
                time.sleep(PAUSA)
                break
            except (requests.RequestException, RuntimeError) as e:
                log(f"ERROR intento {intento} en {nombre}: {e}")
                time.sleep(2 * intento)
        else:
            raise RuntimeError(f"No se pudo descargar {nombre}")
    h = hashlib.sha256()
    with open(destino, "rb") as f:
        for trozo in iter(lambda: f.read(1 << 20), b""):
            h.update(trozo)
    log(f"{nombre} | SHA256={h.hexdigest()}")
    return destino

def leer_filtrado(ruta, col_depto, col_anio=None, anios=None):
    """Lee por trozos y conserva las filas del departamento (y años pedidos), sin alterar valores."""
    for enc in ("utf-8-sig", "latin-1"):
        try:
            cabecera = list(pd.read_csv(ruta, nrows=0, encoding=enc).columns)
            if col_depto not in cabecera:
                raise RuntimeError(f"No existe la columna {col_depto}. Columnas: {cabecera}")
            partes = []
            for ch in pd.read_csv(ruta, dtype=str, encoding=enc, chunksize=200_000, low_memory=False):
                m = ch[col_depto].str.upper().str.strip().isin(DEPARTAMENTO)
                if anios is not None:
                    m &= pd.to_numeric(ch[col_anio], errors="coerce").isin(list(anios))
                partes.append(ch[m])
            return pd.concat(partes, ignore_index=True)
        except UnicodeDecodeError:
            log(f"Codificación {enc} no sirvió para {ruta.name}; se prueba otra")
    raise RuntimeError(f"No se pudo leer {ruta}")

def extraer_seguimiento():
    """Seguimiento-PI: PIA, PIM, devengado y costo. Un archivo trae varios años; se completan los que falten."""
    faltan, partes = set(ANIOS), []
    for anio_archivo in range(ANIOS[-1], ANIOS[0] - 1, -1):
        if not faltan:
            break
        try:
            ruta = descargar(f"{anio_archivo}-Seguimiento-PI.csv")
        except RuntimeError as e:
            log(f"Se omite el archivo {anio_archivo}: {e}")
            continue
        df = leer_filtrado(ruta, "DEPARTAMENTO_META_NOMBRE", "ANO_EJE", faltan)
        hallados = set(pd.to_numeric(df["ANO_EJE"]).astype(int)) if len(df) else set()
        log(f"Archivo {anio_archivo}: {len(df)} filas de Junín; años hallados: {sorted(hallados)}")
        if len(df):
            partes.append(df)
        faltan -= hallados
    if faltan:
        log(f"AVISO: no se hallaron datos de Junín para los años {sorted(faltan)}")
    seg = pd.concat(partes, ignore_index=True)
    seg.to_csv(CRUDOS / f"datos_crudos_{COD_MATRICULA}_mef_seguimiento.csv", index=False, encoding="utf-8")
    return seg

def extraer_detalle():
    """Detalle de inversiones: avance físico, estado, beneficiarios, ubicación (equivale a la ficha F12B)."""
    ruta = descargar("DETALLE_INVERSIONES.csv")
    det = leer_filtrado(ruta, "DEPARTAMENTO")
    det.to_csv(CRUDOS / f"datos_crudos_{COD_MATRICULA}_mef_detalle.csv", index=False, encoding="utf-8")
    return det

if __name__ == "__main__":
    log(f"INICIO 02_scraping_web | matrícula {COD_MATRICULA} | {FECHA_INICIO} a {FECHA_CORTE}")
    revisar_robots()
    seg = extraer_seguimiento()
    det = extraer_detalle()
    cui_seg = set(seg["PRODUCTO_PROYECTO"].dropna().str.strip())
    cui_det = set(det["CODIGO_UNICO"].dropna().str.strip())
    log(f"Seguimiento: {len(seg)} filas | proyectos únicos={len(cui_seg)} | años={sorted(seg['ANO_EJE'].unique())}")
    log(f"Detalle: {len(det)} inversiones de Junín")
    log(f"Proyectos del Seguimiento que cruzan con el Detalle: {len(cui_seg & cui_det)} de {len(cui_seg)}")
    if len(cui_seg) < 1500:
        log("AVISO: menos de 1 500 proyectos; no se cumple el mínimo del temario")
    log("FIN 02_scraping_web")
