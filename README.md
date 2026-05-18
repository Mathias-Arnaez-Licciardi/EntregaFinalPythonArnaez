# MathiBlog - Entrega Final Python Django

Aplicación web estilo blog desarrollada con Python y Django para la entrega final de CoderHouse.

## Funcionalidades

- Home en `/`.
- Vista "Acerca de mí" en `/about/`.
- Listado de pages en `/pages/` con buscador y mensaje "No hay páginas aún".
- Detalle de cada page en `/pages/<id>/`.
- Creación, edición y borrado de pages protegidos por login.
- Modelo principal con título, subtítulo, resumen, contenido enriquecido con CKEditor, imagen y fecha.
- Admin de Django con los modelos registrados.
- App `accounts` para signup, login, logout, perfil, edición de perfil y cambio de contraseña.
- Perfil con nombre, apellido, email, avatar, biografía, link y fecha de nacimiento.
- App `messaging` para enviar, recibir y leer mensajes entre usuarios.
- Herencia de templates desde `blog/templates/blog/base.html`.

## Tecnologías

- Python 3.10+
- Django 4.2
- django-ckeditor
- Pillow
- SQLite en desarrollo

## Instalación

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abrir en el navegador:

```text
http://127.0.0.1:8000/
```

## Orden de prueba recomendado

1. Crear un superusuario e ingresar al admin en `/admin/`.
2. Crear al menos una categoría y un autor.
3. Registrarse desde `/accounts/signup/`.
4. Crear una page desde `/pages/nuevo/`.
5. Ver el listado en `/pages/` y entrar al detalle con "Leer más".
6. Probar editar y borrar una page estando logueado.
7. Editar el perfil desde `/accounts/profile/edit/`.
8. Cambiar la contraseña desde `/accounts/password/`.
9. Crear otro usuario y probar mensajes desde `/messages/`.

## URLs principales

| URL | Descripción |
| --- | --- |
| `/` | Home |
| `/about/` | Acerca de mí |
| `/pages/` | Listado y búsqueda de pages |
| `/pages/<id>/` | Detalle de una page |
| `/pages/nuevo/` | Crear page |
| `/pages/<id>/editar/` | Editar page |
| `/pages/<id>/borrar/` | Borrar page |
| `/accounts/login/` | Login |
| `/accounts/signup/` | Registro |
| `/accounts/profile/` | Perfil |
| `/accounts/profile/edit/` | Editar perfil |
| `/accounts/password/` | Cambiar contraseña |
| `/messages/` | Bandeja de entrada |
| `/messages/new/` | Enviar mensaje |
| `/admin/` | Panel de administración |

## Estructura

```text
blog_project/        Configuración del proyecto
blog/                App principal de pages/blog
accounts/            Usuarios, autenticación y perfiles
messaging/           Mensajería entre usuarios
requirements.txt     Dependencias
.gitignore           Exclusiones del repositorio
```

## Importante para la entrega

El archivo `db.sqlite3` y la carpeta `media/` están excluidos en `.gitignore`, tal como pide la consigna. Para probar en otra computadora hay que ejecutar `python manage.py migrate` y crear contenido nuevo desde el admin o desde la web.

## link video de demostracion
https://drive.google.com/file/d/184ZMegRyiR8Y6je_YZVtFZhVf_ymuW8g/view?usp=sharing 
