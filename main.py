from datetime import datetime
from clima import buscar_ciudad, clima_semana, tipo_de_clima
from historial import cargar_historial, guardar_consulta, borrar_historial
from reportes import grafica_temperaturas, grafica_pastel, exportar_excel, abrir


def saludo(nombre): #1
    """Devuelve un saludo según la hora del día"""
    hora = datetime.now().hour
    if hora < 12:
        momento = "Buenos días"
    elif hora < 19:
        momento = "Buenas tardes"
    else:
        momento = "Buenas noches"
    return f"{momento}, {nombre}"
#1.-Devuelve un saludo según la hora del día


def mostrar_semana(ciudad, dias): #2
    """Imprime el clima de la semana en forma de tabla"""
    print(f"\n{ciudad['nombre']}, {ciudad['pais']}")
    print(f"{'Fecha':<12}{'Mín':>7}{'Máx':>7}{'Lluvia':>10}   Clima")
    for d in dias:
        print(
            f"{d['fecha']:<12}"
            f"{d['temp_min']:>6}°"
            f"{d['temp_max']:>6}°"
            f"{d['precipitacion']:>7} mm"
            f"   {tipo_de_clima(d['codigo_clima'])}"
        )
#2.-Los :<12 y :>6 alinean las columnas para que se vea ordenado


def consultar_clima(): #3
    """Pide una ciudad, muestra su clima y lo guarda en el historial"""
    nombre = input("Ciudad: ").strip()
    if not nombre:
        print("No se ingresó ninguna ciudad.")
        return

    ciudad = buscar_ciudad(nombre)
    if ciudad is None:
        print("No encontré la ciudad. Intenta con otra.")
        return

    dias = clima_semana(ciudad["lat"], ciudad["lon"])
    if not dias:
        print("No pude obtener el clima. Intenta más tarde.")
        return

    mostrar_semana(ciudad, dias)
    guardar_consulta(ciudad, dias)
    print("\nConsulta guardada en el historial.")
#3.-Junta las funciones de clima.py y historial.py en un solo paso


def ver_historial(): #4
    """Muestra el historial de consultas"""
    historial = cargar_historial()
    if not historial:
        print("No hay consultas en el historial.")
        return

    print("\nHISTORIAL")
    for i, c in enumerate(historial, start=1): #5
        minima = min(d["temp_min"] for d in c["dias"])
        maxima = max(d["temp_max"] for d in c["dias"])
        print(f"{i}. {c['consultando_el']} - {c['ciudad']}, {c['pais']} ({minima}° a {maxima}°)")

    eleccion = input("\nNúmero de consulta para ver el detalle (Enter para volver): ").strip() #6
    if eleccion.isdigit() and 1 <= int(eleccion) <= len(historial):
        c = historial[int(eleccion) - 1]
        mostrar_semana({"nombre": c["ciudad"], "pais": c["pais"]}, c["dias"])
#4.-Lee el archivo historial.json y lo muestra numerado
#5.-enumerate da el número de cada consulta empezando por 1
#6.-Si eliges un número, reutiliza mostrar_semana para mostrar la tabla completa de esa consulta


def borrar(): #7
    """Pide confirmación y borra el historial"""
    respuesta = input("¿Estás seguro de que quieres borrar el historial? (s/n): ").strip().lower()
    if respuesta == "s":
        if borrar_historial():
            print("Historial borrado.")
        else:
            print("No había nada en el historial.")
    else:
        print("Operación cancelada.")
#7.-Pide confirmación y borra el historial


def generar_reportes(): #8
    """Genera gráficas y Excel con la última consulta guardada"""
    historial = cargar_historial()
    if not historial:
        print("\nPrimero haz una consulta (opción 1).")
        return

    c = historial[-1]
    ciudad = {"nombre": c["ciudad"], "pais": c["pais"]}
    dias = c["dias"]

    rutas = [
        grafica_temperaturas(ciudad, dias),
        grafica_pastel(ciudad, dias),
        exportar_excel(ciudad, dias),
    ]
    print(f"\nReportes de {ciudad['nombre']} generados en la carpeta 'salidas':")
    for r in rutas:
        print(f" - {r}")

    abrir(rutas[0])
    abrir(rutas[1])
#8.-Usa la última consulta del historial, así no hay que volver a pedir la ciudad


def main():
    nombre = input("Por favor ingresa tu nombre o apodo: ").strip() or "Usuario" #9
    print(f"\n{saludo(nombre)}! Bienvenido a DanClix")
    #9.-Si no se ingresa un nombre, se asigna "Usuario" por defecto

    while True:
        print("\nLe presentamos el menú, escriba el número de lo que guste hacer:")
        print("1. Consultar clima de la semana")
        print("2. Ver historial de consultas")
        print("3. Borrar historial de consultas")
        print("4. Generar gráficas y Excel (última consulta)")
        print("5. Salir")
        opcion = input("Opción: ").strip()

        if opcion == "1":
            consultar_clima()
        elif opcion == "2":
            ver_historial()
        elif opcion == "3":
            borrar()
        elif opcion == "4":
            generar_reportes()
        elif opcion == "5":
            print("¡Hasta luego, Gracias!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")
            
if __name__ == "__main__":
    main()