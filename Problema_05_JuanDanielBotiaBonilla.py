# UNAD 2026
# Fundamentos de Programacion
# Grupo: 213022B_2204
# Fase 5 - Evaluacion Final - Problema 5
# Juan Daniel Botia Bonilla
HORAS = 40
DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]
def inicializar_matriz():
    matriz_horas = [
        ["Trabajador 1", 5, 5, 10, 10, 13],
        ["Trabajador 2", 8, 8, 8, 8, 8],
        ["Trabajador 3", 7, 8, 7, 8, 7],
        ["Trabajador 4", 9, 9, 10, 8, 9]
    ]
    return matriz_horas
def evaluar_jornada(recurso):
    total_horas = 0
    for i in range(1, len(recurso)):
        total_horas = total_horas + recurso[i]
    if total_horas > HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total_horas, clasificacion
def mostrar_informe(matriz_horas):
    print("\n")
    print("           INFORME SEMANAL DE HORAS TRABAJADAS POR EQUIPO                ")
    print("")
    print(f"{'Recurso':<18} {'Lun':>4} {'Mar':>4} {'Mie':>4} {'Jue':>4} {'Vie':>4} {'Total':>7}  {'Clasificacion'}")
    print("")
    cant_sobretiempo = 0
    cant_estandar = 0
    for recurso in matriz_horas:
        nombre = recurso[0]
        total, clasificacion = evaluar_jornada(recurso)
        if clasificacion == "Sobretiempo":
            cant_sobretiempo += 1
        else:
            cant_estandar += 1
        print(
            f"{nombre:<18} {recurso[1]:>4} {recurso[2]:>4} {recurso[3]:>4} "
            f"{recurso[4]:>4} {recurso[5]:>4} {total:>6}h  {clasificacion}"
        )
    print("")
    print(f"Recursos en Sobretiempo (> {HORAS}h): {cant_sobretiempo}")
    print(f"Recursos en Horario estándar (<= {HORAS}h): {cant_estandar}")
    print("")
def registrar_horas_equipo():
    nueva_matriz = []
    print("\n   REGISTRO DE HORAS PARA LOS 4 RECURSOS   ")
    for r in range(1, 5):
        print(f"\nRecurso #{r}:")
        nombre = input("Ingrese el nombre del recurso: ").strip()
        while nombre == "":
            print("El nombre no puede quedar vacio, intente de nuevo.")
            nombre = input("Ingrese el nombre del recurso: ").strip()
        fila = [nombre]
        for dia in DIAS:
            hora_valida = False
            while not hora_valida:
                try:
                    horas = float(input(f"  Horas trabajadas el {dia} (0 a 24): "))
                    if horas >= 0 and horas <= 24:
                        # Si es entero exacto se guarda como entero para que se vea mas limpio
                        if horas.is_integer():
                            horas = int(horas)
                        fila.append(horas)
                        hora_valida = True
                    else:
                        print("  Error: las horas del dia deben estar entre 0 y 24.")
                except ValueError:
                    print("  Error: debe ingresar un valor numerico.")
        nueva_matriz.append(fila)
    return nueva_matriz
def menu_principal():
    matriz_horas = inicializar_matriz()
    opcion = 0
    while opcion != 3:
        print("\n")
        print("   CONTROL DE HORAS SEMANALES - EQUIPO    ")
        print("")
        print("1. Mostrar informe de horas y clasificacion")
        print("2. Ingresar nuevos datos para los 4 recursos")
        print("3. Salir")
        try:
            opcion = int(input("Seleccione una opcion (1-3): "))
        except ValueError:
            print("Opcion no valida, tiene que ingresar un numero.")
            continue
        if opcion == 1:
            mostrar_informe(matriz_horas)
        elif opcion == 2:
            matriz_horas = registrar_horas_equipo()
            print("\nDatos actualizados correctamente.")
            mostrar_informe(matriz_horas)
        elif opcion == 3:
            print("\nGracias por usar el programa. Saliendo...")
        else:
            print("Opcion no reconocida, escoja entre 1 y 3.")
if __name__ == "__main__":
    menu_principal()