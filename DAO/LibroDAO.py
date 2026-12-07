from DAO.Conexion import Conexion


class LibroDAO:

    @staticmethod

    def insertar_libro(
        codigo_libro,
        nombre,
        isbn,
        autor,
        edicion,
        publicacion,
        estado,
        condicion
    ):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            cursor.execute("""

            SELECT CodigoLibro

            FROM Libros

            WHERE CodigoLibro = ?

            """, (codigo_libro,))

            if cursor.fetchone():

                raise Exception(
                    "Ya existe un libro registrado con ese código."
                )

            sql = """
            INSERT INTO Libros
            (
                CodigoLibro,
                Nombre,
                ISBN,
                Autor,
                Edicion,
                Publicacion,
                Estado,
                Condicion
            )
            VALUES
            (?,?,?,?,?,?,?,?)
            """

            cursor.execute(
                sql,
                (
                    codigo_libro,
                    nombre,
                    isbn,
                    autor,
                    edicion,
                    publicacion,
                    estado,
                    condicion
                )
            )

            conexion.commit()

            return True

        except Exception as e:

            print("Error al insertar libro:")
            print(e)

            return str(e)

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def consultar_libros():

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            SELECT *
            FROM Libros
            ORDER BY Nombre
            """

            cursor.execute(sql)

            return cursor.fetchall()

        except Exception as e:

            print("Error al consultar libros:")
            print(e)

            return []

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def buscar_libro(codigo_libro):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            SELECT *
            FROM Libros
            WHERE CodigoLibro = ?
            """

            cursor.execute(
                sql,
                (codigo_libro,)
            )

            return cursor.fetchone()

        except Exception as e:

            print("Error al buscar libro:")
            print(e)

            return None

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def actualizar_libro(
        codigo_libro,
        nombre,
        isbn,
        autor,
        edicion,
        publicacion,
        estado,
        condicion
    ):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            UPDATE Libros
            SET
                Nombre = ?,
                ISBN = ?,
                Autor = ?,
                Edicion = ?,
                Publicacion = ?,
                Estado = ?,
                Condicion = ?
            WHERE CodigoLibro = ?
            """

            cursor.execute(
                sql,
                (
                    nombre,
                    isbn,
                    autor,
                    edicion,
                    publicacion,
                    estado,
                    condicion,
                    codigo_libro
                )
            )

            conexion.commit()

            return True

        except Exception as e:

            print("Error al actualizar libro:")
            print(e)

            return False

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def eliminar_libro(codigo_libro):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            DELETE FROM Libros
            WHERE CodigoLibro = ?
            """

            cursor.execute(
                sql,
                (codigo_libro,)
            )

            conexion.commit()

            return True

        except Exception as e:

            print("Error al eliminar libro:")
            print(e)

            return False

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def inactivar_libro(codigo_libro):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            UPDATE Libros
            SET Estado = 'Inactivo'
            WHERE CodigoLibro = ?
            """

            cursor.execute(
                sql,
                (codigo_libro,)
            )

            conexion.commit()

            return True

        except Exception as e:

            print("Error al inactivar libro:")
            print(e)

            return False

        finally:

            cursor.close()
            conexion.close()
    
    #====metodo que agregue para devolver los incativos        
    @staticmethod
    def restaurar_libro(codigo_libro):
        conexion = Conexion.conectar()
        try:
            cursor = conexion.cursor()
            sql = """
            UPDATE Libros
            SET Estado = 'Disponible',
                Condicion = 'Bueno'
            WHERE CodigoLibro = ?
            """
            cursor.execute(sql, (codigo_libro,))
            conexion.commit()
            return True
        except Exception as e:
            print("Error al restaurar libro:")
            print(e)
            return False
        finally:
            cursor.close()
            conexion.close()