# fop_kis_website

Це веб-сайт для... (тут додайте короткий опис вашого проєкту).

## Налаштування та запуск проєкту

Дотримуйтесь цих кроків, щоб запустити проєкт локально.

### 1. Клонування репозиторію

```bash
git clone https://github.com/Bohdan778/fop_kis_website.git
cd fop_kis_website
```

### 2. Створення та активація віртуального середовища

Це ізолює залежності проєкту.

```bash
# Для Windows
python -m venv venv
venv\Scripts\activate

# Для macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Встановлення залежностей

```bash
pip install -r requirements.txt
```

### 4. Застосування міграцій бази даних

```bash
python manage.py migrate
```

### 5. Запуск сервера для розробки

```bash
python manage.py runserver
```

Після цього відкрийте ваш браузер і перейдіть за адресою [http://127.0.0.1:8000/](http://127.0.0.1:8000/).