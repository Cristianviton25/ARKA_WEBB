from pathlib import Path
import os
import dj_database_url
from dotenv import load_dotenv


# ==================================================
# RUTA PRINCIPAL DEL PROYECTO
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / '.env')


# ==================================================
# SEGURIDAD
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
]

RENDER_HOST = os.getenv('RENDER_EXTERNAL_HOSTNAME')

CSRF_TRUSTED_ORIGINS = []

if RENDER_HOST:

    ALLOWED_HOSTS.append(RENDER_HOST)

    CSRF_TRUSTED_ORIGINS.append(
        f'https://{RENDER_HOST}'
    )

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
# PLANTILLAS HTML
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
# WSGI
# ==================================================

WSGI_APPLICATION = 'arka.wsgi.application'


# ==================================================
# BASE DE DATOS POSTGRESQL
# ==================================================

DATABASE_URL = os.getenv('DATABASE_URL')

if DATABASE_URL:

    # PostgreSQL en Render

    DATABASES = {

        'default': dj_database_url.parse(

            DATABASE_URL,

            conn_max_age=600,

            conn_health_checks=True,

            ssl_require=True,

        )

    }

else:

    # PostgreSQL local

    DATABASES = {

        'default': {

            'ENGINE': 'django.db.backends.postgresql',

            'NAME': os.environ['DB_NAME'],

            'USER': os.environ['DB_USER'],

            'PASSWORD': os.environ['DB_PASSWORD'],

            'HOST': os.getenv('DB_HOST', 'localhost'),

            'PORT': os.getenv('DB_PORT', '5432'),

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
# ARCHIVOS ESTÁTICOS
# ==================================================

STATIC_URL = '/static/'

STATIC_ROOT = BASE_DIR / 'staticfiles'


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
# CLAVE PRIMARIA
# ==================================================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ==================================================
# DJANGO REST FRAMEWORK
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
# AUTENTICACIÓN
# ==================================================

LOGIN_URL = '/admin/login/'

LOGIN_REDIRECT_URL = '/'

LOGOUT_REDIRECT_URL = '/admin/login/'