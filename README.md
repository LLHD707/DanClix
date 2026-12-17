#  DanClix

Aplicación en Python que consulta el clima de los últimos 7 días de cualquier ciudad, guarda un historial y genera gráficas y reportes en Excel. Tiene dos versiones: una de consola y una web hecha con Flask.

##  Funciones
- Saludo personalizado según la hora del día
- Búsqueda de cualquier ciudad del mundo
- Clima de la última semana: temperatura máxima y mínima, lluvia y tipo de clima
- Historial de consultas, con detalle de cada una
- Gráfica de temperaturas y gráfica de pastel por tipo de clima
- Exportación del reporte a Excel (.xlsx)
- Versión web con formulario, tabla y gráficas interactivas

## Recursos utilizados
- Python 3
- [Open-Meteo API](https://open-meteo.com/) (sin API key)
- requests, matplotlib, openpyxl
- Flask y [Chart.js](https://www.chartjs.org/) (versión web)

## Cómo ejecutarlo
```bash
git clone https://github.com/LLHD707/DanClix.git
cd DanClix
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Versión de consola:**
```bash
python main.py
```

**Versión web:**
```bash
python app.py
```
Después abre `http://127.0.0.1:5000` en el navegador.

##  Estructura
| Archivo | Qué hace |
| --- | --- |
| `main.py` | Menú principal y saludo (consola) |
| `app.py` | Servidor Flask (web) |
| `clima.py` | Consultas a la API de Open-Meteo |
| `historial.py` | Guardar, leer y borrar el historial |
| `reportes.py` | Gráficas y exportación a Excel |
| `templates/` | Páginas HTML de la versión web |
| `static/` | Archivos de la web (JavaScript de las gráficas) |

## Próximas mejoras
- Historial y botón de borrar en la versión web
- Descargar el reporte de Excel desde la web
- Comparar el clima de dos ciudades

##  Autora
Danny * [@LLHD707](https://github.com/LLHD707)
