USE BibliotecaDB;
GO

/*====================================
  PERSONAS
====================================*/

INSERT INTO Personas
VALUES
(
'123456',
'Oliver',
'Naranjo',
'Costarricense',
'Ingeniería en Sistemas',
'Soltero',
'2026-01-01',
'2000-05-20',
'88888888',
'oliver@correo.com',
'Estudiante'
);

INSERT INTO Personas
VALUES
(
'654321',
'Ana',
'Rodriguez',
'Costarricense',
'Administración',
'Casada',
'2025-02-10',
'1998-07-15',
'87776655',
'ana@correo.com',
'Docente'
);

GO

/*====================================
  LIBROS
====================================*/

INSERT INTO Libros
VALUES
(
'L001',
'Python POO',
'9781234567890',
'Luis Vargas',
'3',
'2025',
'Disponible',
'Nuevo'
);

INSERT INTO Libros
VALUES
(
'L002',
'Fundamentos de Bases de Datos',
'9789876543210',
'Carlos Brenes',
'2',
'2024',
'Disponible',
'Bueno'
);

INSERT INTO Libros
VALUES
(
'L003',
'Redes Cisco',
'9781112223334',
'Marco Molina',
'1',
'2023',
'Disponible',
'Regular'
);

GO

/*====================================
  PRESTAMOS
====================================*/

INSERT INTO Prestamos
(
    IdPersona,
    CodigoLibro,
    FechaRegistro,
    FechaDevolucion
)
VALUES
(
    '123456',
    'L001',
    GETDATE(),
    DATEADD(DAY,15,GETDATE())
);

GO

/*====================================
  CONSULTAS DE PRUEBA
====================================*/

SELECT * FROM Personas;
SELECT * FROM Libros;
SELECT * FROM Prestamos;
GO