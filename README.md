## DanClix

Es una aplicacion o un sistema realizado en Python que nos ayuda a consultar el clima de los últimos 7 días de cualquier ciudad, este guara un historial y genera una grafica al igual que reportes en Excel.

## Funciones 
- Saludo personalizado según la hora del día
- Búsqueda de cualquier ciudad del mundo
- Clima de la última semana: temperatura máxima y mínima, lluvia y todo tipo de clima
-Historial de consultas, con detalle de cada una
-Opción de temperaturas y gráficas de pasteles por tipo de clima
- Exportación del reporte a Excel (.xlsx)

## Recursos utilizados 
- Python 3
- [Open-Meteo API](https://open-meteo.com/) (sin API key)
- requests, matplotlib, openpyxl

## Cómo ejecutarlo
```bash
git clone https://github.com/LLHD707/DanClix.git
cd DanClix
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Estructura 
|Archivo | Qué hace |
| --- | --- |
| `main.py` | Menú principal y saludo |
| `clima.py` | Consultas a la API de Open-Meteo |
| `historial.py` | Guardar, leer y borrar el historial |
| `reportes.py` | Gráficas y exportación a Excel |


## Próximas mejoras 
- Versión web con Flask
- Comparar el clima de dos ciudades 

## Autora
Danny707 