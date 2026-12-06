from DAO.Conexion import Conexion
from datetime import date


class PrestamoDAO:

    @staticmethod
    def registrar_prestamo(
        id_persona,
        codigo_libro,
        fecha_registro,
        fecha_devolucion
    ):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            # Verificar que el libro esté disponible
            cursor.execute("""
                SELECT Estado
                FROM Libros
                WHERE CodigoLibro = ?
            """, (codigo_libro,))

            libro = cursor.fetchone()

            if libro is None:
                raise Exception("El libro no existe")

            if libro.Estado != "Disponible":
                raise Exception("El libro no está disponible")

            # Registrar préstamo
            cursor.execute("""
                INSERT INTO Prestamos
                (
                    IdPersona,
                    CodigoLibro,
                    FechaRegistro,
                    FechaDevolucion
                )
                VALUES
                (?, ?, ?, ?)
            """,
            (
                id_persona,
                codigo_libro,
                fecha_registro,
                fecha_devolucion
            ))

            # Actualizar estado del libro
            cursor.execute("""
                UPDATE Libros
                SET Estado = 'Prestado'
                WHERE CodigoLibro = ?
            """, (codigo_libro,))

            conexion.commit()

            return True

        except Exception as e:

            print("Error al registrar préstamo:")
            print(e)

            return False

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def registrar_devolucion(id_prestamo):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            # Buscar información del préstamo
            cursor.execute("""
                SELECT
                    CodigoLibro,
                    FechaDevolucion
                FROM Prestamos
                WHERE IdPrestamo = ?
            """, (id_prestamo,))

            prestamo = cursor.fetchone()

            if prestamo is None:
                raise Exception("Préstamo no encontrado")

            codigo_libro = prestamo.CodigoLibro
            fecha_limite = prestamo.FechaDevolucion

            fecha_actual = date.today()

            multa = 0

            if fecha_actual > fecha_limite:

                dias_retraso = (
                    fecha_actual - fecha_limite
                ).days

                multa = dias_retraso * 525

            # Actualizar préstamo
            cursor.execute("""
                UPDATE Prestamos
                SET
                    FechaRealDevolucion = ?,
                    Multa = ?
                WHERE IdPrestamo = ?
            """,
            (
                fecha_actual,
                multa,
                id_prestamo
            ))

            # Liberar libro
            cursor.execute("""
                UPDATE Libros
                SET Estado = 'Disponible'
                WHERE CodigoLibro = ?
            """, (codigo_libro,))

            conexion.commit()

            return multa

        except Exception as e:

            print("Error al registrar devolución:")
            print(e)

            return None

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def consultar_prestamos():

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            cursor.execute("""
                SELECT *
                FROM Prestamos
                ORDER BY FechaRegistro DESC
            """)

            return cursor.fetchall()

        except Exception as e:

            print("Error al consultar préstamos:")
            print(e)

            return []

        finally:

            cursor.close()
            conexion.close()