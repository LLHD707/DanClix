import requests
#Libreria que permite hacer peticiones HTTP a una API.(Comunicarse con paginas web o datos externos para recibir información)

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
CLIMA_URL = "https://api.open-meteo.com/v1/forecast"

#Son las dos URL que nos ayudaran a obtener el clima: la primera da la latitud y longitud de la ciudad que el usuario ingrese, y la segunda da el clima de esa ciudad.


def buscar_ciudad(nombre, idioma="es"): #1
    """Devuelve nombre, país, latitud y longitud de la ciudad, o None si no se encuentra."""
    try: #2
        r = requests.get( #3
            GEO_URL,
            params={"name": nombre, "count": 1, "language": idioma},
            timeout=10, #4
        )
        #1.-Esta función recibe el nombre de la ciudad que se busca
        #2.-Se intenta hacer la conexión con la API
        #3.-Se hace la petición hacia la URL con el nombre de la ciudad
        #4.-Se dan 10 segundos para que la API responda, si no, se detiene

        r.raise_for_status() #5
        #5.-Se asegura que la petición fuera exitosa (código 200) y avisa si salió mal
        resultados = r.json().get("results") #6
    except requests.exceptions.RequestException as e: #7
        print(f"Error al buscar la ciudad: {e}") #8
        return None
        #6.-Se obtiene la respuesta en formato JSON y se extrae la lista de ciudades.
        #7.-Compañera de try: si sale bien se ignora, y si no, Python atrapa el error en "e"
        #8.-Se imprime el error ocurrido durante la búsqueda.

    if not resultados:
        return None

    c = resultados[0] #9
    return {
        "nombre": c["name"],
        "pais": c.get("country", ""),
        "lat": c["latitude"],
        "lon": c["longitude"],
    } #10
#9.-Selecciona la primera ciudad de los resultados.
#10.-Devuelve un diccionario con la información de la ciudad encontrada.


def clima_semana(lat, lon): #1
    """Devuelve una lista con el clima de la semana, o [] si falla."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,weathercode",
        "timezone": "auto",
        "past_days": 7,
        "forecast_days": 1,
    } #2
    try: #3
        r = requests.get(CLIMA_URL, params=params, timeout=10) #4
        r.raise_for_status() #5
        d = r.json().get("daily") #6
    except requests.exceptions.RequestException as e: #7
        print(f"Error al obtener el clima: {e}") #8
        return []

    if not d:
        return []

    dias = []
    for i in range(len(d["time"])): #9
        dias.append({
            "fecha": d["time"][i],
            "temp_max": d["temperature_2m_max"][i],
            "temp_min": d["temperature_2m_min"][i],
            "precipitacion": d["precipitation_sum"][i],
            "codigo_clima": d["weathercode"][i],
        }) #10
    return dias


def tipo_de_clima(codigo):
    """Agrupa el código de Open-Meteo en categorías para las gráficas."""
    if codigo in (0, 1):
        return "Despejado"
    if codigo in (2, 3):
        return "Nublado"
    if codigo in (45, 48):
        return "Neblina"
    if 51 <= codigo <= 67 or 80 <= codigo <= 82:
        return "Lluvia"
    if 71 <= codigo <= 77 or codigo in (85, 86):
        return "Nieve"
    if codigo >= 95:
        return "Tormenta"
    return "Otro"


if __name__ == "__main__":
    ciudad = buscar_ciudad(input("Ingrese el nombre de la ciudad: "))
    if ciudad is None:
        print("Ciudad no encontrada. Lo siento.")
    else:
        print(f"\n{ciudad['nombre']}, {ciudad['pais']}")
        for dia in clima_semana(ciudad["lat"], ciudad["lon"]):
            print(dia["fecha"], dia["temp_min"], dia["temp_max"], tipo_de_clima(dia["codigo_clima"]))