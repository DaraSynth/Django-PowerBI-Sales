# build.sh

#!/usr/bin/env bash
# خروج در صورت بروز خطا (مهم برای محیط پروداکشن)
set -o errexit

# ۱. نصب پکیج ها بر اساس requirements.txt
pip install -r requirements.txt

# ۲. جمع آوری فایل های استاتیک (برای Whitenoise)
python manage.py collectstatic --no-input

# ۳. اعمال تغییرات دیتابیس (ایجاد جداول مدل ها)
python manage.py migrate
