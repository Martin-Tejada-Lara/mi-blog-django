
# Mi Blog Django

Aplicación web desarrollada con Django que permite crear y administrar publicaciones mediante una interfaz web.

## Tecnologías utilizadas

- Python 3.13
- Django 6.1.3
- Pillow 13.0.0
- SQLite

## Funcionalidades

- Listado de publicaciones.
- Visualización del detalle de cada publicación.
- Creación, edición y eliminación de publicaciones.
- Carga y visualización de imágenes.
- Registro de usuarios.
- Inicio y cierre de sesión.
- Perfil de usuario con sus publicaciones.
- Protección de operaciones según el usuario autenticado.

## Instalación

1. Clonar el repositorio:

   ```bash
   git clone URL_DEL_REPOSITORIO
   ```

2. Ingresar a la carpeta:

   ```bash
   cd blog_final
   ```

3. Crear el entorno virtual:

   ```bash
   python -m venv .venv
   ```

4. Activar el entorno virtual:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Instalar dependencias:

   ```bash
   pip install -r requirements.txt
   ```

6. Ejecutar migraciones:

   ```bash
   python manage.py migrate
   ```

7. Iniciar el servidor:

   ```bash
   python manage.py runserver
   ```

8. Abrir en el navegador:

   http://127.0.0.1:8000/

## Autor

Proyecto desarrollado como trabajo final de Django.
