
empleados = []

def calcular_promedio(notas):
    if notas:
        return sum(notas) / len(notas)
    return 0

def clasificar(promedio):
    if promedio >= 8.5:
        return "Sobresaliente"
    elif promedio < 5:
        return "Bajo"
    else:
        return "Aceptable"

def resgistrar_empelado(nombre, notas= None ):
    if notas is None :
        notas=[]
        promedio= calcular_promedio(notas)
        desempeno = clasificar(promedio)
        empleado = {
            "ide": len(empleados)+1,
            "nombre": nombre,
            "notas": notas,
            "promedio": promedio,
            "desempeno": desempeno
        }

    empleados.append(empleado)
    return "empleado"


while True:
    print(
"""\n
 ===============================================
 |Sistema de gestión de desempeño de empleados |
 ===============================================
""")
    print("1. Registrar empleado")
    print("2. Registrar desempeño semanal")
    print("3. Generar reporte de desempeno")
    print("4. Salir")
    print("5. Generar reporte final")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        nombre = input("Nombre del empleado: ")
        empleado = resgistrar_empelado(nombre)
        print(f'Empleado "{empleado['nombre']} "registrar con id {empleado["id"]}')

    elif opcion == "2":
        id_empleado = int(input("ID del empleado: "))
        empleado = next((e for e in empleados if e["id"] == id_empleado), None)
        if empleado:
            notas = []
            print("Ingrese calificaciones de 4 indicadores (0 a 10):")
            for indicador in ["Calidad", "Puntualidad", "Colaboración", "Eficiencia"]:
                nota = float(input(f"{indicador}: "))
                notas.append(nota)
            empleado["notas"] = notas
            empleado["promedio"] = calcular_promedio(notas)
            empleado["desempeno"] = clasificar(empleado["promedio"])
            print(f"Desempeño registrado para {empleado['nombre']}.")
        else:
            print("Empleado no encontrado.")

    elif opcion == "3":
        print("\nreporte de desempeño")
        if not empleados:
            print("No hay empleados registrados.")
        else:
            for empleado in empleados:
             print(f"{empleado['id']}, {empleado['nombre']}, promedio:{empleado['promedio']:.2f}")

    
    elif opcion == "4":
        print("Saliendo del sistema de Recursos Humanos...")
        break

    elif opcion == "5":
        print (input("reporte final: "))
        if not empleados :
            print("no hay empleados registrados")

        else:
            for empleado in empleados:
                promedio = calcular_promedio(empleado['notas'])
                estado = clasificar(promedio)
                print(f"Empleado : {empleado['nombre']}, promedio: {empleado:[.2f]}, estado: {estado}")



    else:
        
        print("Opción inválida, intenta nuevamente.")




