from DAO.PrestamoDAO import PrestamoDAO
from datetime import date, timedelta

resultado = PrestamoDAO.registrar_prestamo(
    "654321",
    "L002",
    date.today(),
    date.today() + timedelta(days=15)
)

if resultado:
    print("Préstamo registrado")
else:
    print("Error")