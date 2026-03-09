# СТАРТ — Django сайт энергетиков

Мобильный промо-сайт бренда **СТАРТ** на Django с двумя страницами:
- главная с большой банкой и круглой кнопкой **«ПОИМЕТЬ»**
- каталог с 4 вкусами и остатками на складе

Проект настроен на **PostgreSQL**.

## Что внутри
- Django 5.2.12
- PostgreSQL backend через `psycopg`
- мобильная адаптация
- 4 товара добавляются автоматически миграцией

## Быстрый запуск

### 1. Создай виртуальное окружение

#### Windows
```bash
python -m venv .venv
.venv\Scripts\activate
```

#### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Установи зависимости
```bash
pip install -r requirements.txt
```

### 3. Подними PostgreSQL
Есть два варианта.

#### Вариант A — локально установленный Postgres
Создай базу и пользователя с такими параметрами:
- база: `start_db`
- пользователь: `start_user`
- пароль: `start_pass`
- хост: `127.0.0.1`
- порт: `5432`

#### Вариант B — через Docker
```bash
docker compose up -d
```

### 4. Укажи переменные окружения
Можно использовать значения по умолчанию из `settings.py`, либо задать свои.

#### Windows PowerShell
```powershell
$env:POSTGRES_DB="start_db"
$env:POSTGRES_USER="start_user"
$env:POSTGRES_PASSWORD="start_pass"
$env:POSTGRES_HOST="127.0.0.1"
$env:POSTGRES_PORT="5432"
$env:DJANGO_DEBUG="True"
```

#### macOS / Linux
```bash
export POSTGRES_DB=start_db
export POSTGRES_USER=start_user
export POSTGRES_PASSWORD=start_pass
export POSTGRES_HOST=127.0.0.1
export POSTGRES_PORT=5432
export DJANGO_DEBUG=True
```

### 5. Примени миграции
```bash
python manage.py migrate
```

После миграций в базу автоматически добавятся 4 энергетика.

### 6. Запусти сервер
```bash
python manage.py runserver
```

Открой в браузере:
```text
http://127.0.0.1:8000/
```

## Админка
Если хочешь зайти в админку:
```bash
python manage.py createsuperuser
```

Адрес админки:
```text
http://127.0.0.1:8000/admin/
```

## Маршруты
- `/` — главная
- `/catalog/` — каталог
- `/admin/` — админка

## Данные ассортимента
В проект уже заложены 4 вкуса:
- NEON BERRY — Клубника + малина
- CITRUS PUNCH — Цитрус + лайм
- ARCTIC MINT — Ледяная мята + лимон
- MANGO STORM — Манго + маракуйя

## Важно
Если у тебя на `5432` уже работает другой PostgreSQL, либо измени настройки контейнера в `docker-compose.yml`, либо поменяй `POSTGRES_PORT` в переменных окружения и в compose-файле.
