--- Toda la información sobre préstamos.
SELECT * FROM Prestamos;

---Ver vista de los libros registrados.
SELECT CodigoLibro, Nombre, Estado
FROM Libros;

--- Toda la información sobre las personas.
SELECT * FROM Personas;

--- Buscar una persona en particular con su ID registrada-

SELECT * FROM Personas
WHERE IdPersona='999999'
--- Buscar una libro en particular con su código registrado-

SELECT * FROM Libros
WHERE CodigoLibro ='L001'
