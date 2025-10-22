Proyecto básico para gestión de tareas con roles (teacher/student)

Requisitos: Docker y Docker Compose

Levantar:

1. En Windows PowerShell desde la carpeta del proyecto:

   docker-compose up --build

2. Ejecutar migraciones (en otro terminal):

   docker-compose run web python manage.py migrate
   docker-compose run web python manage.py createsuperuser

Visitas:
 - http://localhost:8000/   (landing)
 - http://localhost:8000/accounts/login/  (login)
 - Admin: http://localhost:8000/admin/

Siguientes pasos: añadir subida de trabajos, notificaciones y permisos más finos.
