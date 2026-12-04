# Programa para calcular las horas trabajadas semanalmente

# Matriz para almacenar los datos de los recursos
recursos = []

dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

# Registro de los cuatro recursos
for i in range(4):
    print(f"\nRegistro del recurso {i + 1}")

    nombre = input("Ingrese el nombre del recurso: ")

    recurso = [nombre]

    for dia in dias:
        horas = float(input(f"Ingrese las horas trabajadas el {dia}: "))
        recurso.append(horas)

    recursos.append(recurso)


# Funcion para calcular y clasificar las horas
def procesar_recurso(recurso):
    total = sum(recurso[1:])

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion


# Mostrar los resultados
print("\n========== RESULTADOS SEMANALES ==========")

for recurso in recursos:
    total, clasificacion = procesar_recurso(recurso)

    print("------------------------------------------")
    print("Nombre:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)

print("------------------------------------------")
print("Fin del programa")

input("\nPresione Enter para finalizar...")
