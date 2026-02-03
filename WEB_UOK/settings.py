"""
Django settings for WEB_UOK project.
"""

from pathlib import Path
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = "django-insecure-3(6&#ayf%_3@(vr1fci7(r468bs&9(bv_2gb^jz_v18&(%zp=%"

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# แก้ไข ALLOWED_HOSTS ให้รองรับทั้งตัวเล็กและตัวใหญ่
ALLOWED_HOSTS = ['pinma27.pythonanywhere.com', 'Pinma27.pythonanywhere.com', '*']


# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "myapp",
    "django.contrib.humanize",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "WEB_UOK.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / 'templates'],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "WEB_UOK.wsgi.application"


# Database - ตั้งค่า Path แบบ Absolute เพื่อให้รันบน PythonAnywhere ได้แน่นอน
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': '/home/Pinma27/WEB_UOK/db.sqlite3',
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# Internationalization
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
# ตำแหน่งที่จะรวบรวมไฟล์ static ทั้งหมดไว้ที่นี่เพื่อใช้ในการรันจริง
STATIC_ROOT = '/home/Pinma27/WEB_UOK/static'

STATICFILES_DIRS = [
    BASE_DIR / "myapp" / "static",
]

# Media files (สำหรับรูปภาพที่อัปโหลดผ่านหน้า Admin หรือโมเดล)
MEDIA_URL = '/media/'
MEDIA_ROOT = '/home/Pinma27/WEB_UOK/media'


# Default primary key field type
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"