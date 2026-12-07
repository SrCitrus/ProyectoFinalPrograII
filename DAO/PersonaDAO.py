from DAO.Conexion import Conexion


class PersonaDAO:

    @staticmethod
    def insertar_persona(
        id_persona,
        nombre,
        apellidos,
        nacionalidad,
        carrera,
        estado_civil,
        fecha_ingreso,
        fecha_nacimiento,
        telefono,
        correo,
        tipo_persona
    ):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            INSERT INTO Personas
            (
                IdPersona,
                Nombre,
                Apellidos,
                Nacionalidad,
                Carrera,
                EstadoCivil,
                FechaIngreso,
                FechaNacimiento,
                Telefono,
                Correo,
                TipoPersona
            )
            VALUES
            (?,?,?,?,?,?,?,?,?,?,?)
            """

            cursor.execute(
                sql,
                (
                    id_persona,
                    nombre,
                    apellidos,
                    nacionalidad,
                    carrera,
                    estado_civil,
                    fecha_ingreso,
                    fecha_nacimiento,
                    telefono,
                    correo,
                    tipo_persona
                )
            )

            conexion.commit()

            return True

        except Exception as e:

            print("Error al insertar persona:")
            print(e)

            return False

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def consultar_docentes():

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            SELECT *
            FROM Personas
            WHERE TipoPersona = 'DOCENTE'
            """

            cursor.execute(sql)

            return cursor.fetchall()

        except Exception as e:

            print("Error al consultar personas:")
            print(e)

            return []

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def consultar_estudiantes():

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            SELECT *
            FROM Personas
            WHERE TipoPersona = 'ESTUDIANTE'
            """

            cursor.execute(sql)

            return cursor.fetchall()

        except Exception as e:

            print("Error al consultar personas:")
            print(e)

            return []

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def buscar_persona(id_persona):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            SELECT *
            FROM Personas
            WHERE IdPersona = ?
            """

            cursor.execute(
                sql,
                (id_persona,)
            )

            return cursor.fetchone()

        except Exception as e:

            print("Error al buscar persona:")
            print(e)

            return None

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def actualizar_persona(
        id_persona,
        nombre,
        apellidos,
        nacionalidad,
        carrera,
        estado_civil,
        fecha_ingreso,
        fecha_nacimiento,
        telefono,
        correo,
        tipo_persona
    ):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            UPDATE Personas
            SET
                Nombre = ?,
                Apellidos = ?,
                Nacionalidad = ?,
                Carrera = ?,
                EstadoCivil = ?,
                FechaIngreso = ?,
                FechaNacimiento = ?,
                Telefono = ?,
                Correo = ?,
                TipoPersona = ?
            WHERE IdPersona = ?
            """

            cursor.execute(
                sql,
                (
                    nombre,
                    apellidos,
                    nacionalidad,
                    carrera,
                    estado_civil,
                    fecha_ingreso,
                    fecha_nacimiento,
                    telefono,
                    correo,
                    tipo_persona,
                    id_persona
                )
            )

            conexion.commit()

            return True

        except Exception as e:

            print("Error al actualizar persona:")
            print(e)

            return False

        finally:

            cursor.close()
            conexion.close()

    @staticmethod
    def eliminar_persona(id_persona):

        conexion = Conexion.conectar()

        try:

            cursor = conexion.cursor()

            sql = """
            DELETE FROM Personas
            WHERE IdPersona = ?
            """

            cursor.execute(
                sql,
                (id_persona,)
            )

            conexion.commit()

            return True

        except Exception as e:

            print("Error al eliminar persona:")
            print(e)

            return False

        finally:

            cursor.close()
            conexion.close()