-- Script 2: usuario de la aplicación y permisos sobre la base 'diario'
-- Reemplaza 'TU_CONTRASEÑA' por la misma que está en el archivo .env (PASSWORD)
CREATE USER IF NOT EXISTS 'diario'@'localhost' IDENTIFIED BY 'TU_CONTRASEÑA';
GRANT ALL PRIVILEGES ON diario.* TO 'diario'@'localhost';
FLUSH PRIVILEGES;
