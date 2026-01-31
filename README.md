# 🏢 Sistema TCP - Gestión de Negocios

**Sistema de gestión de negocios basado en Gaceta Oficial No. 78 de 2024 (Cuba).**

---

## 👥 Creadores y Equipo

| Rol | Nombre | Descripción |
|-----|--------|-------------|
| **Creador** | **Felix Rodríguez Roble** | Ingeniero y desarrollador principal |
| **Asistente IA** | **IAFasioBoy** | Agente de IA que diseñó y desarrolló el sistema |

Sistema creado con la asistencia de **IAFasioBoy**, quien analizó el código fuente del proyecto principal [tecnotactil-ia](https://github.com/tecnotactil-ia/tecnotactil-ia) y extrajo la lógica necesaria para crear esta miniapp de gestión de negocios.

---

Sistema de gestión de negocios que permite registrar y administrar TCP, MIPYMES y Cooperativas con sus respective socios y actividades económicas.

## 📋 Tabla de Contenido

1. [Características](#-características)
2. [Requisitos Previos](#-requisitos-previos)
3. [Instalación Paso a Paso](#-instalación-paso-a-paso)
4. [Configuración de Base de Datos](#-configuración-de-base-de-datos)
5. [Ejecución](#-ejecución)
6. [Deployment en Producción](#-deployment-en-producción)
7. [Estructura del Proyecto](#-estructura-del-proyecto)
8. [API y Rutas](#-api-y-rutas)
9. [Credenciales y Variables de Entorno](#-credenciales-y-variables-de-entorno)
10. [Contribución](#-contribución)
11. [Licencia](#-licencia)

---

## ✨ Características

- ✅ **Autenticación segura** - Registro, login, verificación de email
- ✅ **Gestión de negocios** - Múltiples negocios por usuario
- ✅ **Clasificación legal** - TCP, MIPYME (micro/pequeña/mediana), Cooperativas
- ✅ **Control de acceso** - Roles RBAC (administrador, usuario)
- ✅ **Socios y colaboradores** - Gestión de personal del negocio
- ✅ **Actividades económicas** - Clasificación CACEI
- ✅ **Interfaz moderna** - Bootstrap 5, responsive design
- ✅ **Arquitectura escalable** - Factory Pattern, Blueprints, SQLAlchemy

---

## 🔧 Requisitos Previos

| Requisito | Versión Mínima | Descripción |
|-----------|----------------|-------------|
| Python | 3.11+ | Intérprete del lenguaje |
| PostgreSQL | 14+ | Base de datos relacional |
| Git | 2.0+ | Control de versiones |
| Ubuntu | 24.04 | Sistema operativo recomendado |

### Verificar instalación

```bash
python3 --version   # Debe mostrar 3.11 o superior
psql --version      # Debe mostrar 14 o superior
git --version       # Debe mostrar 2.0 o superior
```

---

## 🚀 Instalación Paso a Paso

### Paso 1: Clonar el repositorio

```bash
# Ir al directorio donde deseas trabajar
cd /ruta/de/tu/proyecto

# Clonar el repositorio
git clone https://github.com/tecnotactil-ia/sistema_tcp.git

# Entrar al directorio del proyecto
cd sistema_tcp
```

### Paso 2: Crear entorno virtual

```bash
# Crear el entorno virtual
python3 -m venv venv

# Activar el entorno virtual
source venv/bin/activate

# Verificar que está activo
which python
# Debe mostrar: /ruta/de/tu/proyecto/sistema_tcp/venv/bin/python
```

### Paso 3: Instalar dependencias

```bash
# Actualizar pip
pip install --upgrade pip

# Instalar requirements.txt
pip install -r requirements.txt

# Verificar instalación exitosa
pip list | grep -E "Flask|SQLAlchemy|Flask-Login"
# Debe mostrar: Flask, Flask-SQLAlchemy, Flask-Login, etc.
```

### Paso 4: Configurar variables de entorno

```bash
# Copiar el archivo de ejemplo
cp .env.example .env

# Editar el archivo .env con tu editor favorito
nano .env
```

**Contenido del archivo `.env`:**

```env
# ==========================================
# BASE DE DATOS (PostgreSQL)
# ==========================================
# FORMATO: postgresql://usuario:password@host:5432/database
DATABASE_URL=postgresql://molt:password@localhost:5432/sistema_tcp

# ==========================================
# SEGURIDAD
# ==========================================
# IMPORTANTE: Cambiar esta clave en producción!
SECRET_KEY=una-clave-secreta-muy-larga-y-aleatoria-aqui

# ==========================================
# EMAIL (Opcional - para recuperación de contraseña)
# ==========================================
# MAIL_SERVER=smtp.gmail.com
# MAIL_PORT=587
# MAIL_USERNAME=tu@email.com
# MAIL_PASSWORD=tu-contraseña-de-app

# ==========================================
# MODO DEBUG (Solo desarrollo)
# ==========================================
FLASK_DEBUG=True
```

### Paso 5: Crear la base de datos

```bash
# Conectarse a PostgreSQL como superusuario
sudo -u postgres psql

# En el prompt de psql:
CREATE USER molt WITH PASSWORD 'password';
CREATE DATABASE sistema_tcp OWNER molt;
GRANT ALL PRIVILEGES ON DATABASE sistema_tcp TO molt;
\q

# Verificar que funciona
psql -h localhost -U molt -d sistema_tcp -c "\dt"
# Debe mostrar: No relations found. (tablas aún no creadas)
```

### Paso 6: Inicializar la aplicación

```bash
# Volver al directorio del proyecto
cd sistema_tcp

# Activar entorno virtual si no está activo
source venv/bin/activate

# Ejecutar el script de inicialización
python run.py
```

**Primera ejecución:**
- Crea todas las tablas en la base de datos
- Crea los roles por defecto: `administrador`, `usuario`
- Inicia el servidor en `http://localhost:5000`

---

## 🏃 Ejecución

### Modo Desarrollo (con hot reload)

```bash
cd sistema_tcp
source venv/bin/activate
python run.py
```

El servidor estará disponible en: **http://localhost:5000**

### Modo Producción (Gunicorn)

```bash
cd sistema_tcp
source venv/bin/activate

# Instalar gunicorn si no está instalado
pip install gunicorn

# Ejecutar con 4 workers
gunicorn -w 4 -b 127.0.0.1:5000 run:app

# O como daemon
gunicorn -w 4 -b 127.0.0.1:5000 run:app --daemon
```

---

## 🌐 Deployment en Producción

### Con Nginx como proxy reverso

1. **Instalar Nginx**
   ```bash
   sudo apt update
   sudo apt install nginx
   ```

2. **Crear configuración del sitio**
   ```bash
   sudo nano /etc/nginx/sites-available/sistema_tcp
   ```

3. **Contenido del archivo:**
   ```nginx
   server {
       listen 80;
       server_name tu-dominio.com www.tu-dominio.com;
       
       location / {
           proxy_pass http://127.0.0.1:5000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
       }
       
       # Archivos estáticos (opcional - servir directamente)
       location /static/ {
           alias /ruta/a/tu/proyecto/sistema_tcp/app/static/;
           expires 30d;
       }
   }
   ```

4. **Habilitar el sitio**
   ```bash
   sudo ln -s /etc/nginx/sites-available/sistema_tcp /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl reload nginx
   ```

### Con Systemd (servicio)

```bash
# Crear el archivo de servicio
sudo nano /etc/systemd/system/sistema_tcp.service
```

**Contenido:**
```ini
[Unit]
Description=Sistema TCP - Gestión de Negocios
After=network.target postgresql.service

[Service]
User=tu_usuario
WorkingDirectory=/ruta/a/tu/proyecto/sistema_tcp
Environment="PATH=/ruta/a/tu/proyecto/sistema_tcp/venv/bin"
ExecStart=/ruta/a/tu/proyecto/sistema_tcp/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 run:app
Restart=always

[Install]
WantedBy=multi-user.target
```

**Activar el servicio:**
```bash
sudo systemctl daemon-reload
sudo systemctl enable sistema_tcp
sudo systemctl start sistema_tcp
sudo systemctl status sistema_tcp
```

---

## 📁 Estructura del Proyecto

```
sistema_tcp/
├── app/
│   ├── __init__.py              # Factory Pattern - inicializa Flask
│   ├── models/
│   │   ├── user.py              # User, Role (autenticación)
│   │   └── business.py          # Business, BusinessPartner, BusinessActivity
│   ├── decorators/              # Decoradores de acceso
│   │   └── __init__.py          # @login_required, @admin_required
│   ├── routes/
│   │   ├── auth.py              # Rutas de autenticación
│   │   └── business.py          # Rutas de negocio
│   └── templates/               # Plantillas HTML (Jinja2)
│       ├── base.html            # Layout base con Bootstrap 5
│       ├── auth/                # Login, Register, Profile
│       └── business/            # Dashboard, Form, View, Partners, Activities
├── migrations/                  # Migraciones Alembic (pendiente)
├── scripts/                     # Scripts utilitarios
├── config.py                    # Configuración de entornos
├── run.py                       # Punto de entrada
├── requirements.txt             # Dependencias Python
├── .env.example                 # Plantilla de variables de entorno
└── README.md                    # Este archivo
```

---

## 🔌 API y Rutas

### Rutas de Autenticación

| Método | Ruta | Descripción | Acceso |
|--------|------|-------------|--------|
| GET/POST | `/auth/login` | Iniciar sesión | Público |
| GET/POST | `/auth/register` | Registrarse | Público |
| GET | `/auth/logout` | Cerrar sesión | Autenticado |
| GET | `/auth/profile` | Ver perfil | Autenticado |

### Rutas de Negocios

| Método | Ruta | Descripción | Acceso |
|--------|------|-------------|--------|
| GET | `/business/dashboard` | Lista de negocios | Autenticado |
| GET/POST | `/business/new` | Crear negocio | Autenticado |
| GET | `/business/<id>` | Ver negocio | Propietario/Admin |
| GET/POST | `/business/<id>/edit` | Editar negocio | Propietario/Admin |
| GET | `/business/<id>/delete` | Eliminar negocio | Propietario/Admin |
| GET/POST | `/business/<id>/partners` | Gestionar socios | Propietario/Admin |
| GET/POST | `/business/<id>/activities` | Gestionar actividades | Propietario/Admin |

---

## 🔐 Credenciales y Variables de Entorno

### Variables Requeridas

| Variable | Descripción | Ejemplo |
|----------|-------------|---------|
| `DATABASE_URL` | Conexión a PostgreSQL | `postgresql://user:pass@localhost:5432/db` |
| `SECRET_KEY` | Clave para sesiones y CSRF | `cadena-larga-y-aleatoria` |

### Variables Opcionales

| Variable | Descripción | Ejemplo |
|----------|-------------|---------|
| `MAIL_SERVER` | Servidor SMTP | `smtp.gmail.com` |
| `MAIL_PORT` | Puerto SMTP | `587` |
| `MAIL_USERNAME` | Email de envío | `tu@email.com` |
| `MAIL_PASSWORD` | Contraseña de app | `xxxx-xxxx-xxxx` |
| `FLASK_DEBUG` | Modo debug | `True`/`False` |

---

## 🧪 проба (Testing)

```bash
# Ejecutar pruebas unitarias
pytest tests/

# Con cobertura
pytest --cov=app tests/
```

---

## 📦 Agregar Nuevas Funcionalidades

### 1. Crear nuevo modelo

```python
# app/models/nuevo_modelo.py
from app import db

class NuevoModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    # ... más campos
    
    def __repr__(self):
        return f'<NuevoModel {self.nombre}>'
```

### 2. Crear nuevas rutas

```python
# app/routes/nuevo.py
from flask import Blueprint, render_template
from app.decorators import login_required

nuevo_bp = Blueprint('nuevo', __name__)

@nuevo_bp.route('/nuevo')
@login_required
def index():
    return render_template('nuevo/index.html')
```

### 3. Registrar blueprint

```python
# En app/__init__.py
from app.routes.nuevo import nuevo_bp
app.register_blueprint(nuevo_bp)
```

### 4. Crear migraciones

```bash
flask db migrate -m "descripcion del cambio"
flask db upgrade
```

---

## 👤 Usuario Administrador

Para crear un usuario administrador:

1. **Registrarse** normalmente en `/auth/register`
2. **Acceder a la base de datos**:
   ```bash
   psql -h localhost -U molt -d sistema_tcp
   ```
3. **Asignar rol de administrador**:
   ```sql
   -- Buscar el usuario
   SELECT id, username FROM users WHERE username = 'tu_usuario';
   
   -- Asignar rol administrador
   INSERT INTO user_roles (user_id, role_id, assigned_at)
   VALUES (1, 1, NOW());
   ```
4. **Verificar**:
   ```sql
   SELECT u.username, r.name 
   FROM users u
   JOIN user_roles ur ON u.id = ur.user_id
   JOIN roles r ON ur.role_id = r.id;
   ```

---

## 📚 Basado en

Proyecto principal: [tecnotactil-ia/tecnotactil-ia](https://github.com/tecnotactil-ia/tecnotactil-ia)

---

## 🤝 Contribución

1. Fork del repositorio
2. Crear branch: `git checkout -b feature/nueva-funcionalidad`
3. Commit: `git commit -m "Agregar nueva funcionalidad"`
4. Push: `git push origin feature/nueva-funcionalidad`
5. Crear Pull Request

---

## 📄 Licencia

MIT License - Ver archivo [LICENSE](LICENSE) para detalles.

---

## 📞 Soporte

- **Email:** soporte@tecnotactil.com
- **Telegram:** @Tactil

---

⌨️ Creado con ❤️ por [TecnoTactil](https://tecnotactil.com)
