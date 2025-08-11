usuarios = set()

print("Introduce nombres aleatorios. Escribe 'fin' para terminar:")
print(
    "Puedes escribir 'borrar nombre' para eliminar un nombre que hayas metido por error.\n"
)

while True:
    nombre = input("nombre: ").strip()

    if nombre.lower() == "fin":
        break

    if nombre.lower().startswith("borrar "):
        nombre_a_eliminar = nombre[7:].strip()
        usuarios.discard(nombre_a_eliminar)
        print(f"{nombre_a_eliminar} ha sido eliminado de la caja mágica.")
        continue

    usuarios.add(nombre)
    print(f"Contenido actual de la caja mágica: {usuarios}")

print(f"\nUsuarios únicos registrados ({len(usuarios)}):")
for usuario in sorted(usuarios):
    print(f"- {usuario}")
