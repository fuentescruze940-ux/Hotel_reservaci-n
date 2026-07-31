# Hotel Web App

## Requisitos
- Python 3.11+
- MySQL

## Variables de entorno
- `DATABASE_URL`: cadena de conexión a MySQL
- `SECRET_KEY`: clave secreta para Flask

## Ejecutar localmente
```bash
python app.py
```

## Desplegar en Railway
1. Crear un proyecto nuevo en Railway.
2. Conectar este repositorio.
3. Añadir la variable `DATABASE_URL` con la URL de tu base de datos en Railway.
4. Añadir la variable `SECRET_KEY` con un valor seguro.
5. Railway usará el archivo `Procfile` para ejecutar `gunicorn app:app`.
