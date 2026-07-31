-- Script para crear la base de datos y las tablas del sistema hotelero
-- Compatible con MySQL

CREATE DATABASE IF NOT EXISTS hotel_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE hotel_db;

CREATE TABLE IF NOT EXISTS USUARIOS (
    usuario_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    correo VARCHAR(150) NOT NULL UNIQUE,
    telefono VARCHAR(20) NULL,
    contrasena_hash VARCHAR(255) NOT NULL,
    fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS HABITACIONES (
    habitacion_id INT AUTO_INCREMENT PRIMARY KEY,
    numero VARCHAR(10) NOT NULL UNIQUE,
    tipo VARCHAR(50) NOT NULL,
    capacidad INT NOT NULL,
    precio_noche DECIMAL(10,2) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'disponible'
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS RESERVACIONES (
    reservacion_id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    habitacion_id INT NOT NULL,
    fecha_entrada DATE NOT NULL,
    fecha_salida DATE NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente',
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_reservaciones_usuario
        FOREIGN KEY (usuario_id) REFERENCES USUARIOS(usuario_id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_reservaciones_habitacion
        FOREIGN KEY (habitacion_id) REFERENCES HABITACIONES(habitacion_id)
        ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS PAGOS (
    pago_id INT AUTO_INCREMENT PRIMARY KEY,
    reservacion_id INT NOT NULL,
    monto DECIMAL(10,2) NOT NULL,
    metodo_pago VARCHAR(50) NOT NULL,
    fecha_pago DATETIME DEFAULT CURRENT_TIMESTAMP,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente',
    CONSTRAINT fk_pagos_reservacion
        FOREIGN KEY (reservacion_id) REFERENCES RESERVACIONES(reservacion_id)
        ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB;

-- Datos de ejemplo para probar la aplicación
INSERT INTO USUARIOS (nombre, apellido, correo, telefono, contrasena_hash)
VALUES
('Ana', 'García', 'ana.garcia@correo.com', '5551234567', 'hash_demo_ana'),
('Luis', 'Pérez', 'luis.perez@correo.com', '5557654321', 'hash_demo_luis');

INSERT INTO HABITACIONES (numero, tipo, capacidad, precio_noche, estado)
VALUES
('101', 'Sencilla', 1, 800.00, 'disponible'),
('202', 'Doble', 2, 1200.00, 'ocupada'),
('303', 'Suite', 4, 2000.00, 'disponible');

INSERT INTO RESERVACIONES (usuario_id, habitacion_id, fecha_entrada, fecha_salida, estado)
VALUES
(1, 1, '2026-08-01', '2026-08-03', 'confirmada'),
(2, 2, '2026-08-05', '2026-08-07', 'pendiente');

INSERT INTO PAGOS (reservacion_id, monto, metodo_pago, estado)
VALUES
(1, 1600.00, 'Tarjeta de crédito', 'completado'),
(2, 2400.00, 'Transferencia', 'pendiente');

-- Consulta de verificación
SELECT 'Base de datos lista para probar' AS mensaje;
