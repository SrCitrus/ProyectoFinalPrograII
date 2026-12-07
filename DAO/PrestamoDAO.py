from DAO.Conexion import Conexion
from datetime import date


class PrestamoDAO:

    #Registro del préstamo.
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

            # Verificar que el libro esté disponible y exista.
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

            #Validación máximo de 15 días de préstamo.
            dias_prestamo = (
                fecha_devolucion - fecha_registro
            ).days

            if dias_prestamo <= 0:

                raise Exception(
                    "La fecha de devolución debe ser posterior a la fecha de registro."
                )

            if dias_prestamo > 15:

                raise Exception(
                    "La fecha de devolución no puede superar los 15 días."
                )

            #Verificación sobre préstamos pendiente en la persona.

            cursor.execute("""
            SELECT COUNT(*)
            FROM Prestamos
            WHERE IdPersona = ?
            AND FechaRealDevolucion IS NULL
            """, (id_persona,))

            prestamos_pendientes = cursor.fetchone()[0]

            if prestamos_pendientes > 0:

                raise Exception(
                    "La persona posee préstamos pendientes de devolución."
                )

            #Verificación de multas pendientes

            cursor.execute("""
            SELECT COUNT(*)
            FROM Prestamos
            WHERE IdPersona = ?
            AND Multa > 0
            AND MultaPagada = 0
            """, (id_persona,))

            multas_pendientes = cursor.fetchone()[0]

            if multas_pendientes > 0:
                raise Exception(
                    "La persona posee multas pendientes. No es posible continuar."
                )
            
            # Registrar préstamo en SQL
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

            # Actualizar estado del libro a préstado.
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

            return str(e)

        finally:

            cursor.close()
            conexion.close()

    #Registro de devolución según ID del préstamo.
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

            # Actualizar préstamo en SQL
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

            # Liberar libro. Estado a Disponible.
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


    #Pago de multa
    @staticmethod
    def pagar_multa(id_prestamo):

        conexion = Conexion.conectar()

        try:
            cursor = conexion.cursor()

            cursor.execute("""
                UPDATE Prestamos
                SET MultaPagada = 1
                WHERE IdPrestamo = ?
                AND Multa > 0
                AND MultaPagada = 0
            """, (id_prestamo,))

            if cursor.rowcount == 0:
                raise Exception("El préstamo no tiene una multa pendiente de pago.")

            conexion.commit()
            return True

        except Exception as e:
            print("Error al pagar multa:")
            print(e)
            return str(e)

        finally:
            cursor.close()
            conexion.close()

    
    #Consulta de préstamos registrados.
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

    @staticmethod
    def consultar_libros_pendientes():

        conexion = Conexion.conectar()

        try:
            cursor = conexion.cursor()

            cursor.execute("""
                SELECT
                    l.CodigoLibro,
                    l.ISBN,
                    l.Nombre AS Titulo,
                    per.IdPersona,
                    per.TipoPersona,
                    per.Nombre + ' ' + per.Apellidos AS NombrePersona,
                    p.FechaDevolucion
                FROM Prestamos p
                INNER JOIN Libros l ON p.CodigoLibro = l.CodigoLibro
                INNER JOIN Personas per ON p.IdPersona = per.IdPersona
                WHERE p.FechaRealDevolucion IS NULL
                ORDER BY p.FechaDevolucion ASC
            """)

            return cursor.fetchall()

        except Exception as e:
            print("Error al consultar libros pendientes:")
            print(e)
            return []

        finally:
            cursor.close()
            conexion.close()