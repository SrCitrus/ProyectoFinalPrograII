import pyodbc

class Conexion:

    @staticmethod
    def conectar():

        return pyodbc.connect(
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=(localdb)\\MSSQLLocalDB;"
            "DATABASE=BibliotecaDB;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )
        print("Clase Conexion cargada")