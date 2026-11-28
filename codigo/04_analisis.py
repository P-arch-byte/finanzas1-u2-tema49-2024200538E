# Nombres y apellidos: PIERO MARLON YUPANQUI MARTINEZ
# Código de matrícula: 2024200538E
# Tema 49 (Unidad II): Evaluación de la inversión pública en la región Junín: ejecución y rentabilidad social
# Fecha de extracción: 2026-11-27
"""Estimaciones, tablas y figuras del artículo, generadas solo desde datos_procesados."""
from datetime import datetime
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

COD = "2024200538E"
SEMILLA = 538            # últimos cuatro dígitos del código de matrícula (0538)
RAIZ = Path(__file__).resolve().parents[1]
PROC, SAL = RAIZ / "datos_procesados", RAIZ / "salidas"
SAL.mkdir(parents=True, exist_ok=True)
LOG = RAIZ / "log_ejecucion.txt"

def log(msg):
    """Imprime y guarda en log_ejecucion.txt con fecha y hora."""
    linea = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {msg}"
    print(linea)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linea + "\n")

def guardar_tabla(t, nombre, dec=2):
    """Guarda la tabla en CSV y en LaTeX (los encabezados no llevan % ni guiones bajos)."""
    t.to_csv(SAL / f"{nombre}.csv", encoding="utf-8")
    try:
        t.round(dec).to_latex(SAL / f"{nombre}.tex", float_format=f"%.{dec}f")
    except Exception as e:
        log(f"AVISO: no se generó el LaTeX de {nombre}: {e}")
    log(f"Tabla guardada: {nombre} ({len(t)} filas)")

def guardar_fig(fig, nombre):
    """Guarda la figura en PNG y en PDF (vectorial, para LaTeX)."""
    fig.tight_layout()
    fig.savefig(SAL / f"{nombre}.png", dpi=200)
    fig.savefig(SAL / f"{nombre}.pdf")
    plt.close(fig)
    log(f"Figura guardada: {nombre}")

df = pd.read_csv(PROC / f"datos_procesados_{COD}.csv", dtype={"cui": str, "ubigeo": str})
log(f"INICIO 04_analisis | {len(df)} filas x {len(df.columns)} columnas | {df['cui'].nunique()} proyectos")
cp = df[df["con_presupuesto"]].copy()        # proyecto-año con PIM positivo

# ---- Muestra de 10 observaciones para cotejar con el portal del MEF (verificación n.º 1) ----
muestra = cp.sample(10, random_state=SEMILLA)[["cui", "anio", "nombre_proyecto", "costo_actual", "pia", "pim", "devengado"]]
muestra.to_csv(SAL / "muestra_cotejo_10_obs.csv", index=False, encoding="utf-8")
log("Muestra de cotejo guardada: muestra_cotejo_10_obs.csv")

# ---- Tabla 1: estadísticos descriptivos (MEF) ----
nombres = {"pim_real": "PIM real (S/ 2025)", "devengado_real": "Devengado real (S/ 2025)",
           "avance_pim_pct": "Devengado sobre PIM (porcentaje)",
           "avance_costo_pct": "Ejecucion acumulada sobre costo (porcentaje)",
           "avance_fisico_pct": "Avance fisico (porcentaje)",
           "habitantes_beneficiarios": "Habitantes beneficiarios"}
t1 = df[list(nombres)].describe(percentiles=[.25, .5, .75]).T[["count", "mean", "std", "min", "25%", "50%", "75%", "max"]]
t1.index = [nombres[i] for i in t1.index]
t1.columns = ["N", "Media", "Desv. est.", "Min", "P25", "Mediana", "P75", "Max"]
guardar_tabla(t1, "tabla1_descriptivos")

# ---- Tabla 2: ejecución anual en soles reales + contexto macro (MEF + BCRP + Banco Mundial) ----
t2 = cp.groupby("anio").agg(proyectos=("cui", "nunique"), pim_real=("pim_real", "sum"),
                            devengado_real=("devengado_real", "sum"))
t2["pim_real"] /= 1e6
t2["devengado_real"] /= 1e6
t2["avance_agregado"] = t2["devengado_real"] / t2["pim_real"] * 100
macro = df.groupby("anio")[["inflacion_anual_pct", "crecimiento_pbi_pct"]].first()
t2 = t2.join(macro)
t2.columns = ["Proyectos con PIM", "PIM real (mill. S/ 2025)", "Devengado real (mill. S/ 2025)",
              "Avance agregado (porcentaje)", "Inflacion anual IPC (porcentaje)", "Crecimiento PBI (porcentaje)"]
guardar_tabla(t2, "tabla2_ejecucion_anual")

# ---- Figura 1: PIM y devengado reales por año, con el avance agregado ----
fig, ax = plt.subplots(figsize=(8, 4.5))
x = np.arange(len(t2)); w = 0.38
ax.bar(x - w / 2, t2.iloc[:, 1], w, label="PIM real")
ax.bar(x + w / 2, t2.iloc[:, 2], w, label="Devengado real")
ax.set_xticks(x); ax.set_xticklabels(t2.index)
ax.set_ylabel("Millones de soles de 2025"); ax.set_xlabel("Año")
ax2 = ax.twinx(); ax2.plot(x, t2.iloc[:, 3], "k-o", label="Avance agregado")
ax2.set_ylabel("Devengado sobre PIM (porcentaje)")
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc="upper left")
guardar_fig(fig, "figura1_pim_devengado_anual")

# ---- Figura 2: avance agregado frente al crecimiento del PBI (Banco Mundial) ----
fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.scatter(t2.iloc[:, 5], t2.iloc[:, 3])
for anio, fila in t2.iterrows():
    ax.annotate(str(anio), (fila.iloc[5], fila.iloc[3]), textcoords="offset points", xytext=(5, 5))
ax.set_xlabel("Crecimiento del PBI de Peru (porcentaje)"); ax.set_ylabel("Avance agregado (devengado sobre PIM, porcentaje)")
guardar_fig(fig, "figura2_avance_vs_pbi")
r_pbi = t2.iloc[:, 3].corr(t2.iloc[:, 5])
log(f"Correlacion avance agregado vs crecimiento PBI (n={len(t2)} años, exploratoria): {r_pbi:.3f}")

# ---- Tabla 3: ejecución por función (MEF) ----
t3 = cp.groupby("funcion").agg(proyectos=("cui", "nunique"), pim_real=("pim_real", "sum"),
                               devengado_real=("devengado_real", "sum"))
t3["avance"] = t3["devengado_real"] / t3["pim_real"] * 100
t3[["pim_real", "devengado_real"]] /= 1e6
t3 = t3.sort_values("pim_real", ascending=False).head(10)
t3.columns = ["Proyectos", "PIM real (mill. S/ 2025)", "Devengado real (mill. S/ 2025)", "Avance (porcentaje)"]
guardar_tabla(t3, "tabla3_ejecucion_por_funcion")

# ---- Muestra por proyecto: último año disponible ----
ult = df.sort_values("anio").groupby("cui").tail(1)
ok = ult["avance_fisico_pct"].between(0, 100) & ult["avance_fin_det_pct"].between(0, 150)
mfin = ult[ok].copy()
mfin["avance_fin"] = mfin["avance_fin_det_pct"]     # devengado acumulado sobre costo actualizado (Detalle)
log(f"Correlacion AVANCE_EJECUCION (Detalle) vs avance fisico: {ult['avance_ejecucion_det_pct'].corr(ult['avance_fisico_pct']):.3f} (casi identicas: no se usa como avance financiero)")
log(f"Proyectos con avance fisico y de ejecucion validos: {len(mfin)}")

# ---- Figura 3 y Tabla 4: avance físico frente a avance de ejecución (MEF Detalle) ----
fig, ax = plt.subplots(figsize=(6.5, 5))
ax.scatter(mfin["avance_fin"], mfin["avance_fisico_pct"], s=8, alpha=0.35)
ax.plot([0, 100], [0, 100], "r--", label="Igualdad fisico = ejecucion")
ax.set_xlabel("Avance de ejecucion del Detalle (porcentaje)")
ax.set_ylabel("Avance fisico (porcentaje)"); ax.legend()
guardar_fig(fig, "figura3_fisico_vs_financiero")
pear = mfin["avance_fin"].corr(mfin["avance_fisico_pct"])
spear = mfin[["avance_fin", "avance_fisico_pct"]].rank().corr().iloc[0, 1]
brecha = (mfin["avance_fin"] - mfin["avance_fisico_pct"])
t4 = pd.DataFrame({"Valor": [len(mfin), pear, spear, brecha.mean(), brecha.median(),
                             (brecha > 20).mean() * 100, (brecha < -20).mean() * 100]},
                  index=["Proyectos (N)", "Correlacion de Pearson", "Correlacion de Spearman",
                         "Brecha media (ejecucion menos fisico, puntos)", "Brecha mediana (puntos)",
                         "Proyectos con gasto muy por delante de la obra (porcentaje)",
                         "Proyectos con obra muy por delante del gasto (porcentaje)"])
guardar_tabla(t4, "tabla4_brecha_fisico_financiera")

# ---- Tabla 5: costo por beneficiario (aproximación de rentabilidad social) ----
cb = ult[(ult["habitantes_beneficiarios"] > 0) & (ult["costo_actual"] > 0)].copy()
cb["costo_por_beneficiario"] = cb["costo_actual"] / cb["habitantes_beneficiarios"]
t5 = cb.groupby("funcion").agg(proyectos=("cui", "count"), mediana_costo_benef=("costo_por_beneficiario", "median"),
                               mediana_costo_mill=("costo_actual", lambda s: s.median() / 1e6))
t5 = t5[t5["proyectos"] >= 15].sort_values("proyectos", ascending=False).head(10)
t5.columns = ["Proyectos", "Mediana costo por beneficiario (S/)", "Mediana costo del proyecto (mill. S/)"]
guardar_tabla(t5, "tabla5_costo_por_beneficiario")

# ---- Tabla 6: regresión MCO con errores robustos (HC1) ----
try:
    import statsmodels.formula.api as smf
    m = mfin[mfin["costo_actual"] > 0].copy()
    m["ln_costo"] = np.log(m["costo_actual"])
    mod = smf.ols("avance_fisico_pct ~ avance_fin + ln_costo + C(nivel_gobierno)", data=m).fit(cov_type="HC1")
    t6 = pd.DataFrame({"Coeficiente": mod.params, "Error estandar robusto": mod.bse, "p-valor": mod.pvalues})
    t6.index = [i.replace("_", " ").replace("C(nivel gobierno)", "Nivel de gobierno") for i in t6.index]
    guardar_tabla(t6, "tabla6_regresion_avance_fisico", 4)
    log(f"MCO: N={int(mod.nobs)} | R2={mod.rsquared:.3f}")
except Exception as e:
    log(f"AVISO: no se estimó la regresión: {e}")

print("\n=== TABLA 2: EJECUCION ANUAL ===\n", t2.round(2).to_string())
print("\n=== TABLA 3: POR FUNCION ===\n", t3.round(2).to_string())
print("\n=== TABLA 4: BRECHA FISICO-FINANCIERA ===\n", t4.round(2).to_string())
print("\n=== TABLA 5: COSTO POR BENEFICIARIO ===\n", t5.round(2).to_string())
log("FIN 04_analisis")
