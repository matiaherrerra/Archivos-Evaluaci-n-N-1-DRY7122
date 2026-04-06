nombre = input("Ingrese su Nombre: ")
apellido = input("Ingrese su Apellido: ")
seccion = input("Ingrese su Código-Sección: ")
sede = input("Ingrese su Sede: ")

print("\n--- Información del Alumno ---")
print(f"Alumno: {nombre} {apellido}")
print(f"Sección: {seccion} | Sede: {sede}\n")

try:
    vlan = int(input("Ingrese el número de VLAN a consultar: "))

    if vlan >= 1 and vlan <= 1005:
        print("La VLAN corresponde al rango normal.")
    elif vlan >= 1006 and vlan <= 4094:
        print("La VLAN corresponde al rango extendido.")
    else:
        print("El número ingresado no es una VLAN válida (rango 1-4094).")
except ValueError:
    print("Error: Por favor, ingrese solo números enteros para la VLAN.")
