from DAO.Conexion import Conexion


class FuncionarioDAO:

    @staticmethod
    def validar_credenciales(usuario, contrasena):
        conexion = Conexion.conectar()
        try:
            cursor = conexion.cursor()
            cursor.execute("""
                SELECT IdFuncionario, Nombre, Usuario, Estado
                FROM Funcionarios
                WHERE Usuario = ? AND Contrasena = ?
            """, (usuario, contrasena))

            fila = cursor.fetchone()
            if fila is None:
                return False, "Usuario o contraseña incorrectos."

            if str(fila.Estado).strip().lower() != "activo":
                return False, "El funcionario no se encuentra activo. Acceso denegado."

            return True, fila
        except Exception as e:
            print("Error al validar credenciales:", e)
            return False, f"Error de conexión: {e}"
        finally:
            cursor.close()
            conexion.close()

    @staticmethod
    def insertar_funcionario(id_func, nombre, usuario, contrasena, estado):
        conexion = Conexion.conectar()
        try:
            cursor = conexion.cursor()
            cursor.execute("""
                INSERT INTO Funcionarios (IdFuncionario, Nombre, Usuario, Contrasena, Estado)
                VALUES (?, ?, ?, ?, ?)
            """, (id_func, nombre, usuario, contrasena, estado))
            conexion.commit()
            return True
        except Exception as e:
            print("Error al insertar funcionario:", e)
            return False
        finally:
            cursor.close()
            conexion.close()

    @staticmethod
    def consultar_funcionarios():
        conexion = Conexion.conectar()
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM Funcionarios ORDER BY Nombre")
            return cursor.fetchall()
        except Exception as e:
            print("Error al consultar funcionarios:", e)
            return []
        finally:
            cursor.close()
            conexion.close()

    @staticmethod
    def buscar_funcionario(id_func):
        conexion = Conexion.conectar()
        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM Funcionarios WHERE IdFuncionario = ?", (id_func,))
            return cursor.fetchone()
        except Exception as e:
            print("Error al buscar funcionario:", e)
            return None
        finally:
            cursor.close()
            conexion.close()

    @staticmethod
    def actualizar_funcionario(id_func, nombre, usuario, contrasena, estado):
        conexion = Conexion.conectar()
        try:
            cursor = conexion.cursor()
            cursor.execute("""
                UPDATE Funcionarios
                SET Nombre = ?, Usuario = ?, Contrasena = ?, Estado = ?
                WHERE IdFuncionario = ?
            """, (nombre, usuario, contrasena, estado, id_func))
            conexion.commit()
            return True
        except Exception as e:
            print("Error al actualizar funcionario:", e)
            return False
        finally:
            cursor.close()
            conexion.close()

    @staticmethod
    def eliminar_funcionario(id_func):
        conexion = Conexion.conectar()
        try:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM Funcionarios WHERE IdFuncionario = ?", (id_func,))
            conexion.commit()
            return True
        except Exception as e:
            print("Error al eliminar funcionario:", e)
            return False
        finally:
            cursor.close()
            conexion.close()