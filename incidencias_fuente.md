# Incidencias de fuente (numeral 2.4.3)

## 1. Invierte.pe, fichas F12B (ofi5.mef.gob.pe)
- URL: https://ofi5.mef.gob.pe/inviertews/Repseguim/ResumF12B?codigo=2573274 y https://ofi5.mef.gob.pe/robots.txt
- Fecha: 26/11/2026, hacia las 16:45 (hora de Lima), desde Google Colab
- Resultado: ConnectTimeout (HTTPSConnectionPool, Max retries exceeded). No hubo código HTTP: el servidor no respondió.
- Decisión: como vía de descarga programática se usan los CSV oficiales de Datos Abiertos del MEF (Seguimiento de Proyectos de Inversión y Detalle de inversiones), según el numeral 2.4.3.
- Autorización del docente: PENDIENTE DE REGISTRAR (completar con fecha y canal cuando responda).
- Captura de pantalla: adjuntar la captura del error de Colab.

## 2. API CKAN
- https://datosabiertos.mef.gob.pe/api/3/action/package_search respondió HTTP 200 con contenido text/html, no JSON.
- https://datosabiertos.gob.pe/api/3/action/package_search: error de conexión.
- Decisión: la vía API es BCRPData y Banco Mundial; los CSV del MEF se descargan por su URL oficial.

## 3. robots.txt del servidor de archivos del MEF
- https://fs.datosabiertos.mef.gob.pe/robots.txt devolvió HTTP 404: no publica restricciones. Se aplican pausa de 1 segundo y User-Agent identificable.
