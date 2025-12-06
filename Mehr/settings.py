
import os
from pathlib import Path
import dj_database_url

# ساختار پایه دایرکتوری
BASE_DIR = Path(__file__).resolve().parent.parent

# 1. تنظیمات امنیتی کلیدی (SECRET KEY)
# در محیط پروداکشن (Render) از متغیر محیطی استفاده می کند.
SECRET_KEY = os.environ.get('SECRET_KEY', 'your-insecure-key-for-local-development-only') 

# 2. تنظیمات DEBUG و ALLOWED_HOSTS
# DEBUG باید در محیط پروداکشن (Render) خاموش باشد.
DEBUG = 'RENDER_EXTERNAL_HOSTNAME' not in os.environ 

RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME')

if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS = [RENDER_EXTERNAL_HOSTNAME]
else:
    # برای محیط لوکال
    ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# 3. تنظیم اپلیکیشن ها
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # اپلیکیشن های پروژه
    'analytics',
    'rest_framework', # برای API
]

# 4. تنظیمات Middleware (اضافه کردن Whitenoise)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # Whitenoise را در ردیف دوم یا بالاتر اضافه کنید
    'whitenoise.middleware.WhiteNoiseMiddleware', 
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'Mehr.urls'
WSGI_APPLICATION = 'Mehr.wsgi.application'

# 5. تنظیمات TEMPLATES (اصلاح خطا: این بخش برای کارکرد ادمین ضروری است)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# 6. تنظیمات دیتابیس (استفاده از dj_database_url)
# اگر متغیر محیطی DATABASE_URL وجود دارد (در Render)، از PostgreSQL استفاده می شود
if 'DATABASE_URL' in os.environ:
    DATABASES = {
        'default': dj_database_url.config(
            default=os.environ.get('DATABASE_URL'),
            conn_max_age=600
        )
    }
else:
    # برای محیط توسعه لوکال، از SQLite استفاده می کند
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Internationalization
LANGUAGE_CODE = 'fa-ir'
TIME_ZONE = 'Asia/Tehran'
USE_I18N = True
USE_TZ = True


# 7. تنظیمات Static files (برای پروداکشن)
STATIC_URL = '/static/'
# مسیری که فایل های استاتیک در پروداکشن جمع آوری می شوند
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles') 

# Whitenoise: فعال سازی برای مدیریت فایل های استاتیک فشرده و کش شده
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# تنظیم نوع کلید اصلی پیش فرض (Default primary key field type)
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
