# Nombres y apellidos: PIERO MARLON YUPANQUI MARTINEZ
# Código de matrícula: 2024200538E
# Tema 49 (Unidad II): Evaluación de la inversión pública en la región Junín: ejecución y rentabilidad social
# Fecha de extracción: 2026-11-26
"""Vía API: BCRPData (IPC, variación % mensual) y Banco Mundial (crecimiento del PBI de Perú)."""
import hashlib, json, time
from datetime import datetime
from pathlib import Path
import pandas as pd
import requests

# ---------- PARÁMETROS CONGELADOS (numeral 2.4.5) ----------
COD_MATRICULA = "2024200538E"
FECHA_INICIO = "2019-01-01"
FECHA_CORTE = "2025-12-31"
ANIO_INI, ANIO_FIN = int(FECHA_INICIO[:4]), int(FECHA_CORTE[:4])
SERIE_BCRP = "PN01271PM"                 # IPC Lima Metropolitana, variación % mensual
INDICADOR_BM = "NY.GDP.MKTP.KD.ZG"       # Crecimiento del PBI (% anual)
UA = {"User-Agent": "UNCP-Finanzas1-Estudiante/1.0 (uso academico; e_2024200538E@uncp.edu.pe)"}
PAUSA = 1.0                              # pausa mínima entre solicitudes

# ---------- RUTAS RELATIVAS ----------
RAIZ = Path(__file__).resolve().parents[1]
CRUDOS = RAIZ / "datos_crudos"
CRUDOS.mkdir(parents=True, exist_ok=True)
LOG = RAIZ / "log_ejecucion.txt"

def log(msg):
    """Imprime y guarda en log_ejecucion.txt con fecha y hora."""
    linea = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(linea)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linea + "\n")

def pedir(url, params=None):
    """GET con 3 reintentos; registra el código HTTP y respeta la pausa."""
    for intento in range(1, 4):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=90)
            log(f"GET {url} params={params} -> HTTP {r.status_code}")
            time.sleep(PAUSA)
            if r.status_code == 200:
                return r
        except requests.RequestException as e:
            log(f"ERROR intento {intento}: {e}")
        time.sleep(2 * intento)
    raise RuntimeError(f"No se pudo obtener {url}")

def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for trozo in iter(lambda: f.read(1 << 20), b""):
            h.update(trozo)
    return h.hexdigest()

def extraer_bcrp():
    """BCRPData: serie mensual del IPC. Se guarda la respuesta cruda y una tabla."""
    url = (f"https://estadisticas.bcrp.gob.pe/estadisticas/series/api/{SERIE_BCRP}/json/"
           f"{ANIO_INI}-1/{ANIO_FIN}-12")
    r = pedir(url)
    crudo = CRUDOS / f"bcrp_{SERIE_BCRP}_respuesta.json"
    crudo.write_text(r.text, encoding="utf-8")          # evidencia primaria, sin editar
    j = r.json()
    nombre = j["config"]["series"][0]["name"]
    filas = [{"periodo": p["name"], "valor": p["values"][0], "serie": SERIE_BCRP, "nombre_serie": nombre}
             for p in j["periods"]]
    df = pd.DataFrame(filas)
    salida = CRUDOS / f"datos_crudos_{COD_MATRICULA}_bcrp_ipc.csv"
    df.to_csv(salida, index=False, encoding="utf-8")
    nd = (df["valor"] == "n.d.").sum()
    log(f"BCRP {SERIE_BCRP} ({nombre}): {len(df)} meses, {nd} sin dato | SHA256={sha256(salida)}")
    return df

def extraer_banco_mundial():
    """Banco Mundial: crecimiento anual del PBI de Perú."""
    url = f"https://api.worldbank.org/v2/country/PER/indicator/{INDICADOR_BM}"
    r = pedir(url, params={"format": "json", "date": f"{ANIO_INI}:{ANIO_FIN}", "per_page": 100})
    crudo = CRUDOS / f"bancomundial_{INDICADOR_BM}_respuesta.json"
    crudo.write_text(r.text, encoding="utf-8")
    datos = r.json()[1]
    df = pd.DataFrame([{"anio": d["date"], "pais": d["country"]["value"],
                        "indicador": d["indicator"]["id"], "valor": d["value"]} for d in datos])
    salida = CRUDOS / f"datos_crudos_{COD_MATRICULA}_bancomundial_pbi.csv"
    df.to_csv(salida, index=False, encoding="utf-8")
    log(f"Banco Mundial {INDICADOR_BM}: {len(df)} años | SHA256={sha256(salida)}")
    return df

if __name__ == "__main__":
    log(f"INICIO 01_extraccion_api | matrícula {COD_MATRICULA} | {FECHA_INICIO} a {FECHA_CORTE}")
    extraer_bcrp()
    extraer_banco_mundial()
    log("FIN 01_extraccion_api")
