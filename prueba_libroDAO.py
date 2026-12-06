from DAO.LibroDAO import LibroDAO

libros = LibroDAO.consultar_libros()

print("LIBROS REGISTRADOS")
print("-" * 50)

for libro in libros:

    print(f"Código: {libro.CodigoLibro}")
    print(f"Nombre: {libro.Nombre}")
    print(f"Estado: {libro.Estado}")
    print("-" * 50)