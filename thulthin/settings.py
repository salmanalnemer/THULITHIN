from pathlib import Path

# -----------------------------
# المسار الأساسي للمشروع
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent


# -----------------------------
# إعدادات الأمان
# -----------------------------

# المفتاح السري للمشروع (يجب تغييره في الإنتاج)
SECRET_KEY = 'django-insecure-change-this-key'

# وضع التطوير
DEBUG = True

# النطاقات المسموح لها بالوصول للموقع
ALLOWED_HOSTS = []


# -----------------------------
# التطبيقات المثبتة في المشروع
# -----------------------------

INSTALLED_APPS = [

    # تطبيقات Django الأساسية
    'django.contrib.admin',        # لوحة التحكم
    'django.contrib.auth',         # نظام المستخدمين والصلاحيات
    'django.contrib.contenttypes', # أنواع المحتوى
    'django.contrib.sessions',     # الجلسات
    'django.contrib.messages',     # الرسائل
    'django.contrib.staticfiles',  # الملفات الثابتة

    # تطبيقات النظام
    'accounts',        # حسابات المستخدمين
    'portfolio',       # معرض الأعمال
    'services',        # الخدمات
    'orders',          # الطلبات
    'contracts',       # العقود
    'messages_app',    # الدردشة
    'payments',        # الدفع
    'reviews',         # التقييمات
    'notifications',   # الإشعارات
    'dashboard',       # لوحة التحكم
]


# -----------------------------
# نموذج المستخدم المخصص
# -----------------------------
AUTH_USER_MODEL = 'accounts.User'


# -----------------------------
# الوسائط (Middleware)
# -----------------------------

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',            # الحماية
    'django.contrib.sessions.middleware.SessionMiddleware',     # إدارة الجلسات
    'django.middleware.common.CommonMiddleware',                # وظائف عامة
    'django.middleware.csrf.CsrfViewMiddleware',                # حماية CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # المصادقة
    'django.contrib.messages.middleware.MessageMiddleware',     # الرسائل
    'django.middleware.clickjacking.XFrameOptionsMiddleware',   # حماية iframe
]


# -----------------------------
# إعداد ملفات الروابط
# -----------------------------
ROOT_URLCONF = 'thulthin.urls'


# -----------------------------
# إعداد القوالب (HTML Templates)
# -----------------------------

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        # مجلد القوالب الرئيسي
        'DIRS': [BASE_DIR / 'templates'],

        'APP_DIRS': True,

        'OPTIONS': {
            'context_processors': [

                # تمرير الطلب للقوالب
                'django.template.context_processors.request',

                # بيانات المستخدم
                'django.contrib.auth.context_processors.auth',

                # رسائل النظام
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# -----------------------------
# ملف تشغيل المشروع على السيرفر
# -----------------------------
WSGI_APPLICATION = 'thulthin.wsgi.application'


# -----------------------------
# إعداد قاعدة البيانات
# -----------------------------

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # نوع القاعدة
        'NAME': BASE_DIR / 'db.sqlite3',         # ملف القاعدة
    }
}


# -----------------------------
# التحقق من قوة كلمة المرور
# -----------------------------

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


# -----------------------------
# اللغة والمنطقة الزمنية
# -----------------------------

LANGUAGE_CODE = 'ar'

TIME_ZONE = 'Asia/Riyadh'

USE_I18N = True
USE_TZ = True


# -----------------------------
# الملفات الثابتة (CSS / JS)
# -----------------------------

STATIC_URL = 'static/'

STATICFILES_DIRS = [
    BASE_DIR / "static",
]


# -----------------------------
# مجلد رفع الملفات
# -----------------------------

MEDIA_URL = '/media/'

MEDIA_ROOT = BASE_DIR / 'media'


# -----------------------------
# النوع الافتراضي للمفاتيح
# -----------------------------
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'