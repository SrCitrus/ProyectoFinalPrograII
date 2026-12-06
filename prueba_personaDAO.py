from DAO.PersonaDAO import PersonaDAO

try:

    personas = PersonaDAO.consultar_personas()

    print("PERSONAS REGISTRADAS")
    print("-" * 50)

    for persona in personas:

        print(f"ID: {persona.IdPersona}")
        print(f"Nombre: {persona.Nombre}")
        print(f"Correo: {persona.Correo}")
        print("-" * 50)

except Exception as e:

    print("Error:")
    print(e)