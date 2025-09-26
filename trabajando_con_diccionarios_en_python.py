# Crear un diccionario con información personal ficticia (sin "profesion" inicialmente)
informacion_personal = {
    "nombre": "Maria Velez",
    "edad": 19,
    "ciudad": "Machala"
}

# Agregar una nueva clave-valor para la "profesion"
informacion_personal["profesion"] = "Ingeniera"
print(f"Profesión inicial: {informacion_personal['profesion']}")

# Modificar la ciudad después de añadir la profesión, siguiendo el orden de la tarea
print(f"Ciudad actual: {informacion_personal['ciudad']}")
informacion_personal["ciudad"] = "Quito"
print(f"Ciudad modificada: {informacion_personal['ciudad']}")

# Modificar la profesión, siguiendo el orden de la tarea
informacion_personal["profesion"] = "Desarrolladora de Software"
print(f"Profesión modificada: {informacion_personal['profesion']}")


# Verificar si la clave "telefono" existe y agregarla si no
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "0985436741"
    print("Se agregó la clave 'telefono'.")


# Eliminar la clave "edad" (directamente)
del informacion_personal["edad"]
print("Se eliminó la clave 'edad'.")


# Imprimir el diccionario final
print("\nDiccionario final:")
print(informacion_personal)
