# Mi Blog Django

Aplicación web desarrollada con Django y Python que permite crear, visualizar, editar y eliminar publicaciones mediante una interfaz web.

## Tecnologías utilizadas

- Python 3.13
- Django 6.1.3
- Pillow 13.0.0
- python-decouple 3.8
- SQLite
- HTML

## Funcionalidades

- Registro de usuarios.
- Inicio y cierre de sesión.
- Creación de publicaciones.
- Edición y eliminación de publicaciones propias.
- Carga y visualización de imágenes.
- Perfil de usuario con sus publicaciones.
- Control de permisos según el usuario autenticado.
- Panel de administración de Django.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/Martin-Tejada-Lara/mi-blog-django.git
cd mi-blog-django
```

### 2. Crear y activar el entorno virtual

En Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Crear un archivo llamado `.env` dentro de la carpeta `blog_project`.

El archivo debe contener:

```env
SECRET_KEY=colocar-una-clave-secreta
DEBUG=True
```

Para generar una clave secreta nueva, ejecutar:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copiar el resultado y reemplazar el valor de `SECRET_KEY`.

**Importante:** no compartir ni subir el archivo `.env` a GitHub.

### 5. Ejecutar las migraciones

```bash
python manage.py migrate
```

### 6. Iniciar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador:

http://127.0.0.1:8000/

## Autor

Desarrollado como proyecto final de aprendizaje de Django y Python.