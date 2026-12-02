import json
import os
from datetime import datetime

#Ruta del archivo JSON donde se adjunta el programa

ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "historial.json") #1
#1.-El archivo se guardara en la carpeta del proyecto, sin importar donde se ejerza el proyecto

def cargar_historial(): #2
    """Devuelve la lista de consultas, o None si no hay nada"""
    if not os.path.exists(ARCHIVO):
        return None
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f) #3
    except (json.JSONecodeError, OSError):
        return None

    #2.-Si el archivo no existe, regresa None
    #3.-json.load() convierte el texto del archivo en una lista de diccionarios de Python

def guardar_consulta(ciudad, dias): #4
    """Agrega una consulta nueva al historial"""
    historial = cargar_historial() or [] 
    historial.append({
        "consultando_el": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "ciudad": ciudad["nombre"],
        "pais": ciudad["pais"],
        "dias": dias,
    })
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(historial, f, ensure_ascii=False, indent=4) #5

#4.-Se lee el interior, agrega la consulta nueva y vuelve a guardar todo en el archivo
#5.- ensure_ascii=False permite que se guarden caracteres especiales como acentos y ñ, indent=4 lo deja legibre 

def borrar_historial(): #6
    """Borra el archivo del historial. Devuelve True si había algo que borrar """
    if os.path.exists(ARCHIVO):
        os.remove(ARCHIVO)
        return True
    return False
#6.-Borra el archivo del historial si existe y devuelve True, si no existe devuelve False

if __name__ == "__main__":
    from clima import buscar_ciudad, clima_semana

    ciudad = buscar_ciudad("Monterrey")
    if ciudad:
        guardar_consulta(ciudad, clima_semana(ciudad["lat"], ciudad["lon"]))
    print(f"Consulta guardada en el historial: {len(cargar_historial())}")
