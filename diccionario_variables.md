# Diccionario de variables: datos_procesados_2024200538E.csv

22381 observaciones (proyecto x año), 36 variables, 11317 proyectos, años 2019-2025.

| Variable | Definición | Unidad | Frecuencia | Fuente | URL o endpoint | % no nulos |
|---|---|---|---|---|---|---|
| cui | Código del proyecto (PRODUCTO_PROYECTO); llave con el Detalle | texto | - | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| anio | Año de ejecución (ANO_EJE); llave con BCRP y Banco Mundial | año | anual | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| nombre_proyecto | Nombre del proyecto | texto | - | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| nivel_gobierno | Nivel de gobierno de la entidad ejecutora | texto | - | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| sector | Sector | texto | - | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| funcion | Función del gasto | texto | - | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| ejecutora | Unidad ejecutora | texto | - | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| n_fuentes_financ | Número de fuentes de financiamiento del proyecto en el año | conteo | anual | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| costo_actual | Costo actualizado del proyecto (COSTO_ACTUAL) | soles corrientes | anual | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| pia | Presupuesto Institucional de Apertura (suma de fuentes) | soles corrientes | anual | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| pim | Presupuesto Institucional Modificado (suma de fuentes) | soles corrientes | anual | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| devengado | Monto devengado en el año (MONTO_DEVENGADO_ANO_EJE) | soles corrientes | anual | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| ejecucion_acumulada | Ejecución acumulada total (MONTO_EJECUCION_TOTAL) | soles corrientes | anual | MEF Seguimiento-PI | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| ipc_indice | Índice de precios encadenado desde la variación mensual del IPC; promedio anual | índice | anual (de mensual) | BCRPData | https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PN01271PM/json/2019-1/2025-12 | 100.0 |
| inflacion_anual_pct | Inflación anual compuesta desde el IPC mensual | porcentaje | anual (de mensual) | BCRPData | https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PN01271PM/json/2019-1/2025-12 | 100.0 |
| factor_deflactor | Factor para llevar soles de cada año a soles de 2025 | razón | anual | BCRPData (derivada) | https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PN01271PM/json/2019-1/2025-12 | 100.0 |
| crecimiento_pbi_pct | Crecimiento anual del PBI de Perú | porcentaje | anual | Banco Mundial | https://api.worldbank.org/v2/country/PER/indicator/NY.GDP.MKTP.KD.ZG | 100.0 |
| estado | Estado de la inversión | texto | foto actual | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 51.6 |
| situacion | Situación de la inversión | texto | foto actual | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 51.6 |
| tipo_inversion | Tipo de inversión | texto | foto actual | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 51.6 |
| tipologia | Tipología de la inversión | texto | foto actual | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 39.9 |
| monto_viable | Monto de viabilidad | soles corrientes | foto actual | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 51.6 |
| avance_fisico_pct | Avance físico declarado (AVANCE_FISICO) | porcentaje | foto actual | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 40.7 |
| avance_ejecucion_det_pct | Columna AVANCE_EJECUCION del Detalle. DEFINICIÓN OFICIAL PENDIENTE de verificar; casi idéntica al avance físico; no se usa como avance financiero | porcentaje | foto actual | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 50.8 |
| habitantes_beneficiarios | Habitantes beneficiarios declarados (NUM_HABITANTES_BENEF) | personas | foto actual | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 38.7 |
| provincia | Provincia | texto | - | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 51.6 |
| distrito | Distrito | texto | - | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 51.6 |
| ubigeo | Código de ubigeo | texto | - | MEF Detalle de inversiones | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 51.6 |
| avance_fin_det_pct | (Devengado acumulado al año anterior + devengado del año actual) / costo actualizado | porcentaje | foto actual | MEF Detalle de inversiones (derivada) | https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv | 51.6 |
| en_detalle | Indica si el proyecto cruza con el Detalle | lógica | - | Derivada | - | 100.0 |
| avance_pim_pct | Devengado / PIM | porcentaje | anual | MEF Seguimiento-PI (derivada) | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 90.5 |
| avance_costo_pct | Ejecución acumulada / costo actualizado | porcentaje | anual | MEF Seguimiento-PI (derivada) | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 95.9 |
| pim_real | PIM en soles constantes de 2025 | soles de 2025 | anual | Derivada (MEF y BCRPData) | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| devengado_real | Devengado en soles constantes de 2025 | soles de 2025 | anual | Derivada (MEF y BCRPData) | https://fs.datosabiertos.mef.gob.pe/datastorefiles/<AAAA>-Seguimiento-PI.csv | 100.0 |
| con_presupuesto | PIM mayor que cero en el año | lógica | anual | Derivada | - | 100.0 |
| atipico_avance | Avance mayor a 150 por ciento (se marca, no se elimina) | lógica | anual | Derivada | - | 100.0 |
