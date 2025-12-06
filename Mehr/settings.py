
import os
from pathlib import Path
import dj_database_url
from decouple import config # برای مدیریت SECRET_KEY در لوکال (اختیاری)

# ساختار پایه دایرکتوری
BASE_DIR = Path(__file__).resolve().parent.parent

# 1. تنظیمات امنیتی کلیدی (SECRET KEY)
# در محیط پروداکشن (Render) از متغیر محیطی استفاده می کند.
# در محیط توسعه (لوکال) می توانید از یک مقدار پیش فرض یا .env استفاده کنید.
SECRET_KEY = os.environ.get('SECRET_KEY', 'your-insecure-key-for-local-development-only') 

# 2. تنظیمات DEBUG
# DEBUG باید در محیط پروداکشن (Render) خاموش باشد.
DEBUG = 'RENDER_EXTERNAL_HOSTNAME' not in os.environ 

# 3. تنظیمات ALLOWED_HOSTS
# برای امنیت، فقط هاست های مجاز باید دسترسی داشته باشند.
RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME')

if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS = [RENDER_EXTERNAL_HOSTNAME]
else:
    # برای محیط لوکال
    ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# 4. تنظیم اپلیکیشن ها
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # اپلیکیشن های اضافه شده
    'analytics',
    'rest_framework', # برای API
]

# 5. تنظیمات Middleware
# Whitenoise برای مدیریت فایل های استاتیک در پروداکشن
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # اضافه کردن Whitenoise در ردیف دوم یا بالاتر
    'whitenoise.middleware.WhiteNoiseMiddleware', 
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'Mehr.urls'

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

WSGI_APPLICATION = 'Mehr.wsgi.application'


# 6. تنظیمات دیتابیس
# در محیط Render از متغیر محیطی DATABASE_URL استفاده می کند
if 'DATABASE_URL' in os.environ:
    DATABASES = {
        'default': dj_database_url.config(
            default=os.environ.get('DATABASE_URL'),
            conn_max_age=600 # اتصال را باز نگه می دارد
        )
    }
else:
    # برای محیط توسعه لوکال از SQLite استفاده می کند
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }


# Password validation
# ... (بدون تغییر)

# Internationalization
LANGUAGE_CODE = 'fa-ir' # فارسی
TIME_ZONE = 'Asia/Tehran'
USE_I18N = True
USE_TZ = True


# 7. تنظیمات Static files (CSS, JavaScript, Images)

STATIC_URL = '/static/'
# مسیری که فایل های استاتیک در پروداکشن جمع آوری می شوند
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles') 

# Whitenoise: اطمینان از فشرده سازی و کش شدن فایل های استاتیک
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'


# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
