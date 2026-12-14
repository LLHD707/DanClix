import os
import subprocess
from collections import Counter
from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook
from openpyxl.styles import Font

from clima import tipo_de_clima


#1.-"Agg" guarda las graficas como imagen sin abrir ventana, asi no falla en Lnux

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "salidas")#2
#2.- Todo lo que se genere se guardara en la carpeta de "salidas"

def crear_ruta(nombre_base, ciudad, extension):
    """Crea la carpeta si no existe un nombre único para el archivo"""
    os.makedirs(CARPETA, exist_ok=True)
    marca = datetime.now().strftime("%Y%m%d_%H%M%S")
    ciudad_limpia = ciudad["nombre"].replace(" ", "_")
    return os.path.join(CARPETA, f"{nombre_base}_{ciudad_limpia}_{marca}.{extension}")

def abrir(ruta): #3
    """Abre el archivo con el programa prdeterminado de Linux o Windows"""
    try:
        subprocess.Popen(["xdg-open", ruta])
    except OSError:
        pass
    #3.- xdg-open abre imagenes y Excel con la app que tengas instalada

def grafica_temperaturas(ciudad, dias):#4
    """Grafíca de líneas con la máxima y minima de cada dia y la guarda en un archivo PNG""" 
    fechas = [d["fecha"][5:] for d in dias]
    maximas = [d["temp_max"] for d in dias]
    minimas = [d["temp_min"] for d in dias]   

    plt.figure(figsize=(9, 5))
    plt.plot(fechas, maximas, marker="o", color="tomato", label="Máxima")
    plt.plot(fechas, minimas, marker="o", color="steelblue", label="Mínima")
    plt.fill_between(fechas, minimas, maximas, alpha=0.15)
    plt.title(f"Temperaturas en {ciudad['nombre']}, {ciudad['pais']}")
    plt.xlabel("Fecha (mes-día)")
    plt.ylabel("Temperatura (°C)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    ruta = crear_ruta("temperaturas", ciudad, "png")
    plt.savefig(ruta, dpi=150)
    plt.close()
    return ruta
#4.- DEevuelve la ruta del archivo para poderla mostrar o abrirla

def grafica_pastel(ciudad, dias): #5
    """Grafica de pastel con los días por tipo de clima"""
    conteo = Counter(tipo_de_clima(d["codigo_clima"])for d in dias)
    plt.figure(figsize=(6, 6))
    plt.pie(conteo.values(), labels=conteo.keys(), autopct="%1.0f%%", startangle=90)
    plt.title(f"Tipos de clima en {ciudad['nombre']}, {ciudad['pais']}")
    plt.tight_layout()

    ruta = crear_ruta("pastel", ciudad, "png")
    plt.savefig(ruta, dpi=150)
    plt.close()
    return ruta

#5.- Counter cuenta cuantos dias hubo de cada tipo de clima y devuelve un diccionario con el conteo

def exportar_excel(ciudad, dias): #6
    """Guarda la semana en un archivo de Excel"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Clima semanal"

    ws.append(["Fecha", "Mín (°C)", "Máx (°C)", "Lluvia (mm)", "Clima"])
    for celda in ws[1]:
        celda.font = Font(bold=True)
    
    for d in dias:
        ws.append([
            d["fecha"],
            d["temp_min"],
            d["temp_max"],
            d["precipitacion"],
            tipo_de_clima(d["codigo_clima"])
        ])    

    for columna, ancho in zip("ABCDE", (12, 10, 10, 13, 12)):
        ws.column_dimensions[columna].width = ancho

    ruta = crear_ruta("reporte", ciudad, "xlsx")
    wb.save(ruta)
    return ruta

#6.- openpyxl crea el Excel; ws.append agrega una fila a la vez