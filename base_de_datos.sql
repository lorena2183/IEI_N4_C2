
CREATE DATABASE IF NOT EXISTS `diario`
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;


CREATE USER IF NOT EXISTS 'diario'@'localhost'
    IDENTIFIED BY 'CAMBIAR_POR_TU_CONTRASENA';


GRANT ALL PRIVILEGES ON `diario`.* TO 'diario'@'localhost';

FLUSH PRIVILEGES;

SHOW GRANTS FOR 'diario'@'localhost';