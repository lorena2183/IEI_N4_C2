# Diario Personal 

## 1. Descripción del proyecto

**Diario Personal** es una aplicación web desarrollada con Django que permite a los usuarios registrar y organizar sus experiencias, pensamientos y actividades diarias.

El sistema permite crear entradas de diario, clasificarlas mediante categorías y etiquetas, registrar estados de ánimo y niveles de importancia, además de consultar el historial de cambios asociados a las entradas.

La aplicación cuenta con una interfaz web para administrar la información y una API REST desarrollada con Django REST Framework para realizar operaciones CRUD sobre los modelos del sistema.

## 2. Tecnologías utilizadas

Para el desarrollo del proyecto se utilizaron las siguientes tecnologías:

- **Python:** lenguaje de programación principal.
- **Django:** framework para el desarrollo Backend.
- **Django REST Framework:** creación de serializadores, ViewSets y API REST.
- **MySQL:** sistema de gestión de base de datos.
- **HTML:** estructura de las páginas web.
- **CSS:** diseño y estilos de la aplicación.
- **JavaScript:** funcionalidades de interacción.
- **Bootstrap:** framework para el diseño de la interfaz.
- **jQuery:** biblioteca JavaScript.
- **DataTables:** herramienta para mejorar la visualización y organización de tablas.
- **Python Decouple:** gestión de variables de entorno.

## 3. Estructura del proyecto

El proyecto está organizado de la siguiente manera:

```text
IEI_N4_C2/
│
├── django_core/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── diario_personal/
│   ├── fixtures/
│   │   ├── Usuario.json
│   │   ├── Categoria.json
│   │   ├── Etiqueta.json
│   │   ├── EntradaDiario.json
│   │   └── HistorialEntrada.json
│   │
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── serializer.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   ├── css/
│   │   ├── bootstrap.css
│   │   ├── datatables.css
│   │   └── estilos.css
│   │
│   └── js/
│       ├── bootstrap.bundle.js
│       ├── datatables.js
│       └── jQuery v4.0.0.js
│
├── ambiente/
├── Evidencias.docx
├── manage.py
├── requirements.txt
└── README.md
```

## 4. Creación y activación del ambiente virtual

Para mantener aisladas las dependencias del proyecto, se utiliza un ambiente virtual de Python.

Para crearlo desde el directorio principal del proyecto, se ejecuta:

```bash
python -m venv ambiente
```

Para activar el ambiente virtual en Windows mediante PowerShell:

```powershell
.\ambiente\Scripts\Activate.ps1
```

Si se utiliza CMD:

```cmd
ambiente\Scripts\activate.bat
```

Para desactivar el ambiente virtual:

```bash
deactivate
```

## 5. Instalación de dependencias

Con el ambiente virtual activado, se deben instalar las dependencias necesarias mediante el archivo `requirements.txt`:

```bash
python -m pip install --upgrade pip
```

```bash
pip install -r requirements.txt
```

Entre las principales dependencias se encuentran:

- Django.
- Django REST Framework.
- mysqlclient.
- python-decouple.
- SQLAlchemy.

## 6. Configuración de la base de datos

El proyecto utiliza MySQL como sistema de gestión de base de datos.

Primero se debe crear la base de datos y un usuario con los permisos correspondientes.

Ejemplo de creación:

```sql
CREATE DATABASE diario_personal;
```

Creación del usuario:

```sql
CREATE USER 'usuario_diario'@'localhost'
IDENTIFIED BY 'tu_contrasena';
```

Asignación de permisos:

```sql
GRANT ALL PRIVILEGES ON diario_personal.*
TO 'usuario_diario'@'localhost';
```

Aplicación de los privilegios:

```sql
FLUSH PRIVILEGES;
```

Los datos de conexión se configuran mediante variables de entorno para evitar almacenar credenciales directamente en el código.

## 7. Configuración de variables de entorno

Para proteger los datos sensibles del proyecto se utiliza la biblioteca `python-decouple`.

En el directorio principal, donde se encuentra `manage.py`, se debe crear un archivo llamado `.env`.

Su estructura debe ser la siguiente:

```env
SECRET_KEY=tu_clave_secreta
DEBUG=True

NAME=diario_personal
HOST=localhost
PORT=3306
USER=usuario_diario
PASSWORD=tu_contrasena
```

En `django_core/settings.py` se utiliza `config()` para recuperar las variables de entorno.

La configuración permite obtener:

- SECRET_KEY: clave secreta de Django.
- DEBUG: modo de depuración.
- NAME: nombre de la base de datos.
- HOST: servidor de MySQL.
- PORT: puerto de conexión.
- USER: usuario de la base de datos.
- PASSWORD: contraseña de conexión.

El archivo `.env` no debe publicarse en el repositorio de GitHub.

## 8. Modelo de datos

El proyecto cuenta con cinco modelos principales, definidos en `diario_personal/models.py`.

### 8.1 Usuario

Almacena la información de los usuarios registrados en la aplicación.

Sus principales atributos son:

- nombre_usuario.
- email.
- contrasena.
- fecha_nacimiento.
- created_at.
- updated_at.

### 8.2 Categoría

Permite clasificar las entradas del diario según diferentes temas.

Sus atributos son:

- nombre.
- descripcion.
- created_at.
- updated_at.

### 8.3 Etiqueta

Permite agregar etiquetas a las entradas para facilitar su organización.

Sus atributos son:

- nombre.
- created_at.
- updated_at.

### 8.4 EntradaDiario

Almacena las experiencias y pensamientos registrados por cada usuario.

Sus atributos son:

- usuario.
- categoria.
- etiquetas.
- titulo.
- contenido.
- fecha.
- hora.
- estado_animo.
- nivel_importancia.
- created_at.
- updated_at.

Este modelo se relaciona con Usuario y Categoria mediante claves foráneas y con Etiqueta mediante una relación muchos a muchos.

### 8.5 HistorialEntrada

Permite registrar los cambios de estado asociados a una entrada del diario.

Sus atributos son:

- entrada.
- estado_anterior.
- estado_nuevo.
- fecha_cambio.
- comentario.

Se relaciona con EntradaDiario mediante una clave foránea.

## 9. Migraciones de la base de datos

Django utiliza migraciones para mantener sincronizados los modelos del proyecto con la estructura de la base de datos.

Para generar nuevas migraciones:

```bash
python manage.py makemigrations
```

Para aplicar las migraciones:

```bash
python manage.py migrate
```

Cada vez que se modifica la estructura de un modelo, se deben generar y aplicar las migraciones correspondientes.

## 10. Datos iniciales de la aplicación (Fixtures)

El proyecto incorpora archivos JSON dentro del directorio:

```text
diario_personal/fixtures/
```

Estos archivos permiten cargar datos iniciales en la base de datos.

Los archivos disponibles son:

- Usuario.json
- Categoria.json
- Etiqueta.json
- EntradaDiario.json
- HistorialEntrada.json

Para cargar los datos se utiliza el comando `loaddata`.

Ejemplo:

```bash
python manage.py loaddata diario_personal/fixtures/Categoria.json
```

Se puede repetir el procedimiento con los demás archivos JSON, respetando las relaciones entre los modelos.

## 11. Administrador de Django

Los cinco modelos del proyecto se encuentran registrados en `diario_personal/admin.py`.

Esto permite administrar los registros desde el panel administrativo de Django.

Para crear un superusuario:

```bash
python manage.py createsuperuser
```

Para ingresar al administrador, se utiliza:

```text
http://127.0.0.1:8000/admin/
```

## 12. Django REST Framework

El proyecto incorpora Django REST Framework para trabajar con una API REST.

Se encuentra instalado y agregado en `INSTALLED_APPS` dentro de `django_core/settings.py`.

### 12.1 Serializadores

En el archivo `diario_personal/serializer.py` se encuentran los serializadores de los cinco modelos:

- UsuarioSerializer.
- CategoriaSerializer.
- EtiquetaSerializer.
- EntradaDiarioSerializer.
- HistorialEntradaSerializer.

Estos utilizan `ModelSerializer` para convertir los datos de los modelos a formato JSON y facilitar su procesamiento mediante la API.

### 12.2 ViewSets

En `diario_personal/views.py` se implementan los siguientes ViewSets:

- UsuarioViewSet.
- CategoriaViewSet.
- EtiquetaViewSet.
- EntradaDiarioViewSet.
- HistorialEntradaViewSet.

Estos permiten realizar operaciones de creación, consulta, modificación y eliminación de registros mediante solicitudes HTTP.

### 12.3 Rutas de la API

Las rutas se configuran mediante `routers.DefaultRouter()` en `diario_personal/urls.py`.

Los endpoints principales son:

| Recurso | Endpoint |
|---|---|
| Usuarios | `/diario_personal/Usuario/` |
| Categorías | `/diario_personal/Categoria/` |
| Etiquetas | `/diario_personal/Etiqueta/` |
| Entradas | `/diario_personal/EntradaDiario/` |
| Historial | `/diario_personal/HistorialEntrada/` |

Los endpoints permiten trabajar con los siguientes métodos HTTP:

- GET: consultar registros.
- POST: crear registros.
- PUT: actualizar registros completos.
- PATCH: actualizar registros parcialmente.
- DELETE: eliminar registros.

## 13. CRUD manual mediante vistas basadas en clases (CBV)

Además de la API REST, el proyecto cuenta con operaciones CRUD tradicionales mediante vistas basadas en clases de Django.

Estas vistas permiten administrar la información desde las plantillas HTML de la aplicación.

Se utilizan las siguientes vistas:

- **ListView:** muestra los registros almacenados.
- **DetailView:** permite consultar el detalle de un registro.
- **CreateView:** permite crear nuevos registros.
- **UpdateView:** permite modificar registros existentes.
- **DeleteView:** permite eliminar registros mediante una confirmación.

Estas operaciones se encuentran implementadas para los cinco modelos principales:

- Usuario.
- Categoría.
- Etiqueta.
- Entrada del diario.
- Historial de entrada.

### 13.1 Formularios

Los formularios se encuentran definidos en `diario_personal/forms.py`.

Se utiliza `ModelForm` para generar formularios relacionados directamente con los modelos.

Los formularios implementados son:

- UsuarioForm.
- CategoriaForm.
- EtiquetaForm.
- EntradaDiarioForm.
- HistorialEntradaForm.

También se utilizan widgets personalizados para mejorar la presentación de los campos, como TextInput, EmailInput, PasswordInput, Textarea, Select, SelectMultiple, DateInput, TimeInput y NumberInput.

### 13.2 Plantillas HTML

Las plantillas se encuentran dentro de:

```text
diario_personal/templates/diario_personal/
```

La aplicación utiliza una plantilla base llamada `base.html`, que permite mantener una estructura visual común en las distintas páginas.

También cuenta con plantillas específicas para:

- Inicio de sesión.
- Usuarios.
- Categorías.
- Etiquetas.
- Entradas del diario.
- Historial.
- Formularios.
- Confirmación de eliminación.
- Página de error 404.

## 14. Funcionamiento de la aplicación

La aplicación cuenta con una pantalla de bienvenida que permite iniciar sesión mediante el nombre de usuario y contraseña.

Una vez iniciada la sesión, el usuario puede acceder a las diferentes funcionalidades del sistema.

Entre las principales funcionalidades se encuentran:

1. Registro y administración de usuarios.
2. Creación, consulta, modificación y eliminación de categorías.
3. Administración de etiquetas.
4. Creación y administración de entradas personales.
5. Registro del estado de ánimo.
6. Asignación de niveles de importancia a las entradas.
7. Asociación de entradas con categorías y etiquetas.
8. Consulta y administración del historial de cambios.
9. Cierre de sesión.

Las vistas privadas utilizan mecanismos de sesión para restringir el acceso a usuarios que no hayan iniciado sesión.

## 15. Archivos estáticos

Los archivos estáticos se encuentran en el directorio principal `static/`.

Su organización es la siguiente:

**CSS:**

- bootstrap.css
- datatables.css
- estilos.css

**JavaScript:**

- bootstrap.bundle.js
- datatables.js
- jQuery v4.0.0.js

Estos archivos permiten aplicar estilos, mejorar la presentación de las tablas y agregar funcionalidades de interacción a la interfaz.

La configuración de archivos estáticos se encuentra en `django_core/settings.py`, mediante `STATIC_URL` y `STATICFILES_DIRS`.

## 16. Ejecución del proyecto

Una vez configurado el ambiente virtual, instaladas las dependencias y preparada la base de datos, se puede iniciar el servidor de desarrollo mediante:

```bash
python manage.py runserver
```

La aplicación estará disponible en:

```text
http://127.0.0.1:8000/
```

La pantalla de inicio permite acceder al sistema mediante las credenciales de un usuario registrado.

La API REST se encuentra disponible bajo la ruta:

```text
http://127.0.0.1:8000/diario_personal/
```

El administrador de Django se encuentra disponible en:

```text
http://127.0.0.1:8000/admin/
```

## 17. Pruebas automatizadas

Las pruebas se encuentran en `diario_personal/tests/test_project.py` y utilizan una base SQLite aislada definida en `django_core/test_settings.py`.

Para ejecutarlas:

```bash
python manage.py test diario_personal.tests.test_project --settings=django_core.test_settings
```

Las pruebas verifican la autenticación, el cambio de estado, el error 404, el registro, la seguridad de los serializadores y la protección de la API.

## 18. Autoría

Proyecto desarrollado como parte de la asignatura de programación Backend, utilizando Django, MySQL y Django REST Framework.

**Nombre del proyecto:** Diario Personal.

**Framework principal:** Django.

**Base de datos:** MySQL.

**Lenguaje de programación:** Python..