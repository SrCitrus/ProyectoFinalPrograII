CREATE DATABASE BibliotecaDB;
GO

USE BibliotecaDB;
GO

/*==================================================
 TABLA PERSONAS
==================================================*/
CREATE TABLE Personas (
    IdPersona VARCHAR(20) NOT NULL,
    Nombre VARCHAR(50) NOT NULL,
    Apellidos VARCHAR(80) NOT NULL,
    Nacionalidad VARCHAR(50) NOT NULL,
    Carrera VARCHAR(100) NOT NULL,
    EstadoCivil VARCHAR(20) NOT NULL,
    FechaIngreso DATE NOT NULL,
    FechaNacimiento DATE NOT NULL,
    Telefono VARCHAR(20) NOT NULL,
    Correo VARCHAR(100) NOT NULL,
    TipoPersona VARCHAR(15) NOT NULL,

    CONSTRAINT PK_Personas
        PRIMARY KEY (IdPersona),

    CONSTRAINT UQ_Personas_Correo
        UNIQUE (Correo),

    CONSTRAINT CK_Personas_Tipo
        CHECK (TipoPersona IN ('Estudiante','Docente'))
);
GO


/*==================================================
 TABLA LIBROS
==================================================*/
CREATE TABLE Libros (
    CodigoLibro VARCHAR(20) NOT NULL,
    Nombre VARCHAR(150) NOT NULL,
    ISBN VARCHAR(30) NOT NULL,
    Autor VARCHAR(100) NOT NULL,
    Edicion VARCHAR(30) NOT NULL,
    Publicacion VARCHAR(50) NOT NULL,
    Estado VARCHAR(15) NOT NULL,
    Condicion VARCHAR(20) NOT NULL,

    CONSTRAINT PK_Libros
        PRIMARY KEY (CodigoLibro),

    CONSTRAINT UQ_Libros_ISBN
        UNIQUE (ISBN),

    CONSTRAINT CK_Libros_Estado
        CHECK (Estado IN ('Disponible','Prestado','Inactivo')),

    CONSTRAINT CK_Libros_Condicion
        CHECK (Condicion IN ('Nuevo','Bueno','Regular','Deteriorado'))
    USE BibliotecaDB;
    GO
    ALTER TABLE Libros
    ADD PublicoMeta VARCHAR(50) NOT NULL DEFAULT 'General',
    CantidadDisponible INT NOT NULL DEFAULT 1;
    GO
    ALTER TABLE Libros
    ADD CONSTRAINT CK_Libros_Cantidad
    CHECK (CantidadDisponible >= 0);
    GO
);
GO


/*==================================================
 TABLA PRESTAMOS
==================================================*/
CREATE TABLE Prestamos (
    IdPrestamo INT IDENTITY(1,1) NOT NULL,
    IdPersona VARCHAR(20) NOT NULL,
    CodigoLibro VARCHAR(20) NOT NULL,
    FechaRegistro DATE NOT NULL,
    FechaDevolucion DATE NOT NULL,
    FechaRealDevolucion DATE NULL,
    Multa DECIMAL(10,2) DEFAULT 0,
    MultaPagada BIT NOT NULL DEFAULT 0,

    CONSTRAINT PK_Prestamos
        PRIMARY KEY (IdPrestamo),

    CONSTRAINT FK_Prestamos_Personas
        FOREIGN KEY (IdPersona)
        REFERENCES Personas(IdPersona),

    CONSTRAINT FK_Prestamos_Libros
        FOREIGN KEY (CodigoLibro)
        REFERENCES Libros(CodigoLibro),

    CONSTRAINT CK_FechasPrestamo
        CHECK (FechaDevolucion >= FechaRegistro),

    CONSTRAINT CK_Multa
        CHECK (Multa >= 0)
);
GO
/*==================================================
FUNCIONARIOS
==================================================*/

CREATE TABLE Funcionarios (
    IdFuncionario VARCHAR(20) NOT NULL,
    Nombre VARCHAR(100) NOT NULL,
    Usuario VARCHAR(50) NOT NULL,
    Contrasena VARCHAR(100) NOT NULL,
    Estado VARCHAR(15) NOT NULL,

    CONSTRAINT PK_Funcionarios
        PRIMARY KEY (IdFuncionario),

    CONSTRAINT UQ_Funcionarios_Usuario
        UNIQUE (Usuario),

    CONSTRAINT CK_Funcionarios_Estado
        CHECK (Estado IN ('Activo', 'Inactivo'))
);
GO

-- Usuario inicial para poder ingresar al sistema
INSERT INTO Funcionarios (IdFuncionario, Nombre, Usuario, Contrasena, Estado)
VALUES ('100000', 'Administrador', 'admin', '1234', 'Activo');
GO

/*==================================================
 ÍNDICES
==================================================*/
CREATE INDEX IX_Prestamos_Persona
ON Prestamos(IdPersona);
GO

