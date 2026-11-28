# Finanzas I (055D) - Unidad II - Tema 49
**Evaluación de la inversión pública en la región Junín: ejecución y rentabilidad social**

- Estudiante: Piero Marlon Yupanqui Martínez
- Código de matrícula: 2024200538E
- Docente: Dr. Ciro Iván Machacuay Meza. UNCP, 2026-II
- Repositorio: https://github.com/P-arch-byte/finanzas1-u2-tema49-2024200538E

## Base de datos
- Periodo: FECHA_INICIO = 2019-01-01, FECHA_CORTE = 2025-12-31 (constantes en los scripts).
- Extracción final: 2026-11-28 (hora exacta de cada paso en log_ejecucion.txt, en UTC; Lima es UTC-5).
- datos_procesados_2024200538E.csv: 22381 filas (proyecto x año), 36 columnas, 11317 proyectos de Junín.
- Alcance: proyectos ubicados en Junín (Seguimiento: DEPARTAMENTO_META_NOMBRE; Detalle: DEPARTAMENTO).
- **SHA-256 de datos_procesados_2024200538E.csv:** a95775aa771572b28da498fd49e050b901ab49ad385f0c72372882eaa4906e65
- Los datos crudos incluidos están filtrados a Junín y sin editar. Los archivos nacionales originales del MEF (unos 2 GB) no se adjuntan por tamaño; su hash está en el log y se vuelven a descargar con el script 02.

## Vías de extracción
| Vía | Fuente | Endpoint |
|---|---|---|
| API | BCRPData, IPC Lima Metropolitana, variación mensual (PN01271PM) | https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PN01271PM/json/2019-1/2025-12 |
| API | Banco Mundial, crecimiento del PBI de Perú | https://api.worldbank.org/v2/country/PER/indicator/NY.GDP.MKTP.KD.ZG?format=json&date=2019:2025 |
| Descarga programática (numeral 2.4.3) | MEF, Seguimiento de Proyectos de Inversión | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv |
| Descarga programática (numeral 2.4.3) | MEF, Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv |

Llaves de unión: CUI + año (Seguimiento), CUI (Detalle), año (BCRP y Banco Mundial). Ninguna fuente requiere clave (ver .env.example).

## Orden de ejecución (desde la carpeta codigo/)
```
pip install -r ../requirements.txt
python 01_extraccion_api.py
python 02_scraping_web.py
python 03_limpieza_datos.py
python 04_analisis.py
```
El script 02 descarga unos 2 GB y tarda varios minutos. Las tablas y figuras se guardan en salidas/.

## Entorno
Python 3.13.18. Librerías: ver requirements.txt. Semilla aleatoria: 538 (últimos cuatro dígitos del código de matrícula).

## Limitaciones
- El Detalle es una foto actual por proyecto, no una serie anual.
- Los resultados de avance físico frente a financiero valen solo para los proyectos que declaran avance físico.
- La rentabilidad social se aproxima con costo por beneficiario y eficiencia físico-financiera; no se calculan VAN ni TIR sociales.
- La definición oficial de AVANCE_EJECUCION del Detalle está pendiente de verificar y esa columna no se usa como avance financiero.

## Hash de los archivos descargados (última corrida, extracto del log)
```
[2026-11-28 16:48:25] BCRP PN01271PM (Índice de precios Lima Metropolitana (var% mensual) - IPC): 84 meses, 0 sin dato | SHA256=0bb2a9eb80c31b2de15c285c3fab7f5383fb4c9c6441c1b233dbc3bfc295f08f
[2026-11-28 16:48:26] Banco Mundial NY.GDP.MKTP.KD.ZG: 7 años | SHA256=64cce548b197b2cc2f82da689bbdb2a8e56d02946dd2933c3337904f1758aac3
[2026-11-28 16:48:40] 2025-Seguimiento-PI.csv | SHA256=09ca53c79f3416adde4dfa12ea4304993381358207eb86e364a16f207a88e426
[2026-11-28 16:48:55] DETALLE_INVERSIONES.csv | SHA256=ecf5a3c3551a689f90e1d4bee6edb2017f5f6d8eb5b0a0d8a2ec070e38ba8b28
[2026-11-28 16:50:17] datos_procesados: 8974 filas x 36 columnas | proyectos=3771 | SHA256=a555256c80bd3e59166bbf261bc853c7d353632eaec070d0776c536fb516eee9
[2026-11-28 16:50:22] datos_procesados: 8974 filas x 36 columnas | proyectos=3771 | SHA256=a555256c80bd3e59166bbf261bc853c7d353632eaec070d0776c536fb516eee9
[2026-11-28 16:50:39] datos_procesados: 8974 filas x 35 columnas | proyectos=3771 | SHA256=76ef8eb5f290a144a141164b249525428ce05aff968802d2c4fcb25ca7e03927
[2026-11-28 16:52:04] 2019-Seguimiento-PI.csv | SHA256=fe48317b8ed76459368a7baae0a512c21ab78d8fe2386506fed1d875280562e8
[2026-11-28 16:52:19] 2020-Seguimiento-PI.csv | SHA256=3c6f893c9c0a35c527c76734586e56680c8f5cda257d8e9dfaf5653a1d571ba0
[2026-11-28 16:52:34] 2021-Seguimiento-PI.csv | SHA256=548e886f63259e5e481ec7defc54c463630799f31b4ca1ff7d408366fcd04291
[2026-11-28 16:52:50] 2022-Seguimiento-PI.csv | SHA256=27d7191a09b573bb7dbdd1a07dcce6ec8ad43b17836167326a10e8141e4854f5
[2026-11-28 16:53:05] 2023-Seguimiento-PI.csv | SHA256=36ff8d4f5c20229d30e309ed7d1b7834a7ca65ca6e0e3217903e716a238bc41b
[2026-11-28 16:53:20] 2024-Seguimiento-PI.csv | SHA256=8e8efb2848aaa9903dfaadaa8fe861ae17ec0093eded6d9029eb6dea53e1a91a
[2026-11-28 16:53:33] 2025-Seguimiento-PI.csv | SHA256=09ca53c79f3416adde4dfa12ea4304993381358207eb86e364a16f207a88e426
[2026-11-28 16:53:46] DETALLE_INVERSIONES.csv | SHA256=ecf5a3c3551a689f90e1d4bee6edb2017f5f6d8eb5b0a0d8a2ec070e38ba8b28
[2026-11-28 16:54:09] datos_procesados: 22381 filas x 35 columnas | proyectos=11317 | SHA256=d9bf0dd818bd21c29049a0440bbdfffa5460ff68af229047923ec66a9e5eed27
[2026-11-28 16:54:24] datos_procesados: 22381 filas x 36 columnas | proyectos=11317 | SHA256=a95775aa771572b28da498fd49e050b901ab49ad385f0c72372882eaa4906e65
```
