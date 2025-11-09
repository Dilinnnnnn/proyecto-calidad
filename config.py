"""
Configuración central de la aplicación
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Rutas del proyecto
BASE_DIR = Path(__file__).parent
DATABASE_DIR = BASE_DIR / "database"
SRC_DIR = BASE_DIR / "src"

# Configuración de la base de datos
DATABASE_PATH = DATABASE_DIR / "plataforma_educativa.db"

# Configuración de seguridad
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
JWT_EXPIRATION_HOURS = int(os.getenv('JWT_EXPIRATION_HOURS', 24))

# Configuración del servidor
HOST = os.getenv('HOST', '127.0.0.1')
PORT = int(os.getenv('PORT', 5000))
DEBUG = os.getenv('FLASK_DEBUG', 'True') == 'True'
