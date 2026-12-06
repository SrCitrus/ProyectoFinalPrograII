from Conexion import Conexion

try:
    conexion = Conexion.conectar()

    print("Conectado")

    conexion.close()

except Exception as e:
    
    print("Error:")
    print(e)