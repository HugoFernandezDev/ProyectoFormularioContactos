📘 ProyectoFormularioContactos

CloudContacts es una aplicación web desarrollada con Flask, MySQL y desplegada en un entorno de producción utilizando Gunicorn, Systemd y Nginx en servidores EC2 de AWS.

Permite registrar contactos mediante un formulario y mostrarlos en una tabla dinámica. Incluye validación de datos, conexión segura a MySQL en otra instancia EC2 y arquitectura profesional lista para escalar.

🚀 Demo en Producción

La aplicación está disponible en:

👉 http://34.239.161.187

(El tráfico es manejado por Nginx → Gunicorn → Flask)

🧩 Características Principales

Registro de contactos con nombre, correo, teléfono y fecha.

Validación para evitar correos duplicados.

Listado de contactos desde MySQL.

Despliegue profesional:

Servidor Web: Flask + Gunicorn + Nginx

Servidor DB: MySQL (EC2 privada)

Conexión interna por IP privada (mayor seguridad).

Variables de entorno con .env.

🏗️ Arquitectura del Proyecto
CLIENTE
   ↓
NGINX (Puerto 80)
   ↓
Gunicorn (Puerto 5000)
   ↓
Flask App (app.py)
   ↓
MySQL Server (otra EC2 por red privada)

📦 Tecnologías Utilizadas

Python 3.10

Flask

MySQL

Gunicorn

Nginx

python-dotenv

AWS EC2

Ubuntu 22.04 LTS

📁 Estructura del Repositorio
ProyectoFormularioContactos/
│── app.py
│── .env.example
│── utils/
│     └── db.py
│── templates/
│     ├── index.html
│     └── contacts.html
│── static/
│── requirements.txt
└── README.md

⚙️ Variables de Entorno

Crear un archivo .env en la raíz:

DB_HOST=172.31.xx.xx
DB_USER=cloudcontacts
DB_PASSWORD=TuClaveSegura
DB_NAME=db_cloudcontacts
SECRET_KEY=SuperSecretKey2025!
FLASK_ENV=production

🧪 Ejecución en Local

Clonar el repositorio:

git clone https://github.com/HugoFernandezDev/ProyectoFormularioContactos
cd ProyectoFormularioContactos


Crear entorno virtual:

python3 -m venv venv
source venv/bin/activate


Instalar dependencias:

pip install -r requirements.txt


Crear el archivo .env.

Ejecutar:

python3 app.py

🚀 Despliegue en AWS (EC2)
1. Instalar dependencias
sudo apt update
sudo apt install python3-pip python3-venv nginx -y

2. Crear entorno virtual
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn

3. Crear servicio systemd

Archivo: /etc/systemd/system/cloudcontacts.service

[Unit]
Description=Gunicorn instance to serve CloudContacts Flask App
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/home/ubuntu/ProyectoFormularioContactos
Environment="PATH=/home/ubuntu/ProyectoFormularioContactos/venv/bin"
ExecStart=/home/ubuntu/ProyectoFormularioContactos/venv/bin/gunicorn --workers 3 --bind 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target


Activar:

sudo systemctl daemon-reload
sudo systemctl start cloudcontacts
sudo systemctl enable cloudcontacts

4. Configurar Nginx

Archivo: /etc/nginx/sites-available/cloudcontacts

server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}


Habilitar el sitio:

sudo ln -s /etc/nginx/sites-available/cloudcontacts /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl restart nginx

🧪 Pruebas en Producción

Acceder a la página principal

Registrar contactos

Ver el listado dinámico

Verificar conexión Web ↔ DB

🛡️ Seguridad Recomendada

Configurar HTTPS:

sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx

👨‍💻 Autor

Desarrollado por Hugo Fernández
Proyecto final desplegado en AWS EC2.
