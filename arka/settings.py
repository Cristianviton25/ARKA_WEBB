from pathlib import Path
import os
from dotenv import load_dotenv


# ==================================================
# RUTA PRINCIPAL DEL PROYECTO
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / '.env')


# ==================================================
# CONFIGURACIÓN DE SEGURIDAD
# ==================================================

SECRET_KEY = os.environ['SECRET_KEY']

DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'


# ==================================================
# HOSTS PERMITIDOS
# ==================================================

ALLOWED_HOSTS = [
    'localhost',
    '127.0.0.1',
    '10.0.2.2',
    '10.3.46.20',
    '192.168.101.8',
    '172.20.10.2',
]

# Dominio de Render
RENDER_HOST = os.getenv('RENDER_EXTERNAL_HOSTNAME')

# Dominio de Railway
RAILWAY_HOST = os.getenv('RAILWAY_PUBLIC_DOMAIN')

CSRF_TRUSTED_ORIGINS = []

for host in [RENDER_HOST, RAILWAY_HOST]:

    if host:

        ALLOWED_HOSTS.append(host)

        CSRF_TRUSTED_ORIGINS.append(
            f'https://{host}'
        )


# Seguridad para servidores en la nube

if RENDER_HOST or RAILWAY_HOST:

    SECURE_PROXY_SSL_HEADER = (
        'HTTP_X_FORWARDED_PROTO',
        'https'
    )

    SECURE_SSL_REDIRECT = True

    SESSION_COOKIE_SECURE = True

    CSRF_COOKIE_SECURE = True


# ==================================================
# APLICACIONES INSTALADAS
# ==================================================

INSTALLED_APPS = [

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Django REST Framework
    'rest_framework',
    'rest_framework.authtoken',

    # Aplicaciones de ARKA
    'evaluaciones',

]


# ==================================================
# MIDDLEWARE
# ==================================================

MIDDLEWARE = [

    'django.middleware.security.SecurityMiddleware',

    # Archivos estáticos para Railway y Render
    'whitenoise.middleware.WhiteNoiseMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',

    'django.middleware.common.CommonMiddleware',

    'django.middleware.csrf.CsrfViewMiddleware',

    'django.contrib.auth.middleware.AuthenticationMiddleware',

    'django.contrib.messages.middleware.MessageMiddleware',

    'django.middleware.clickjacking.XFrameOptionsMiddleware',

]


# ==================================================
# CONFIGURACIÓN DE URLS
# ==================================================

ROOT_URLCONF = 'arka.urls'


# ==================================================
# CONFIGURACIÓN DE PLANTILLAS HTML
# ==================================================

TEMPLATES = [

    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        'DIRS': [],

        'APP_DIRS': True,

        'OPTIONS': {

            'context_processors': [

                'django.template.context_processors.request',

                'django.contrib.auth.context_processors.auth',

                'django.contrib.messages.context_processors.messages',

            ],

        },

    },

]


# ==================================================
# CONFIGURACIÓN WSGI
# ==================================================

WSGI_APPLICATION = 'arka.wsgi.application'


# ==================================================
# BASE DE DATOS MYSQL
# ==================================================

DATABASES = {

    'default': {

        'ENGINE': 'django.db.backends.mysql',

        'NAME': os.environ['DB_NAME'],

        'USER': os.environ['DB_USER'],

        'PASSWORD': os.environ['DB_PASSWORD'],

        'HOST': os.environ['DB_HOST'],

        'PORT': os.getenv('DB_PORT', '3306'),

        'OPTIONS': {

            'charset': 'utf8mb4',

        },

    }

}


# ==================================================
# VALIDACIÓN DE CONTRASEÑAS
# ==================================================

AUTH_PASSWORD_VALIDATORS = [

    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },

    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },

    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },

    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },

]


# ==================================================
# IDIOMA Y ZONA HORARIA
# ==================================================

LANGUAGE_CODE = 'es-co'

TIME_ZONE = 'America/Bogota'

USE_I18N = True

USE_TZ = True


# ==================================================
# ARCHIVOS ESTÁTICOS: CSS, IMÁGENES Y JAVASCRIPT
# ==================================================

STATIC_URL = '/static/'

STATIC_ROOT = BASE_DIR / 'staticfiles'


# WhiteNoise para producción

if not DEBUG:

    STORAGES = {

        'default': {

            'BACKEND': 'django.core.files.storage.FileSystemStorage',

        },

        'staticfiles': {

            'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',

        },

    }


# ==================================================
# CONFIGURACIÓN DE LA CLAVE PRIMARIA
# ==================================================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ==================================================
# CONFIGURACIÓN DE DJANGO REST FRAMEWORK
# ==================================================

REST_FRAMEWORK = {

    'DEFAULT_AUTHENTICATION_CLASSES': [

        'rest_framework.authentication.TokenAuthentication',

        'rest_framework.authentication.SessionAuthentication',

    ],

    'DEFAULT_PERMISSION_CLASSES': [

        'rest_framework.permissions.IsAdminUser',

    ],

}


# ==================================================
# AUTENTICACIÓN DE LA PÁGINA WEB
# ==================================================

LOGIN_URL = '/admin/login/'

LOGIN_REDIRECT_URL = '/'

LOGOUT_REDIRECT_URL = '/admin/login/'