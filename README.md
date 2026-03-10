## О проекте

EduPath AI - это веб-платформа для персонализированного подбора учебных материалов на основе интересов пользователя. Система использует Content-Based Filtering для рекомендации курсов, статей и видео.

### Ключевые возможности

- Каталог учебных материалов с фильтрацией
- Регистрация и JWT-аутентификация
- Выбор интересов (тегов) в профиле
- Персонализированные рекомендации
- История просмотров
- Поиск по материалам

## Технологический стек

### Backend
- **FastAPI** - современный веб-фреймворк
- **SQLAlchemy** - ORM для работы с БД
- **PostgreSQL** - реляционная база данных
- **bcrypt** - хеширование паролей
- **JWT** - аутентификация
- **Pydantic** - валидация данных

### Frontend
- **Vue 3** - прогрессивный JavaScript-фреймворк
- **Vite** - быстрая сборка
- **Pinia** - управление состоянием
- **Vue Router** - маршрутизация
- **Tailwind CSS** - стилизация
- **Axios** - HTTP-клиент

### Инфраструктура
- **Docker** & **Docker Compose** - контейнеризация
- **Nginx** - reverse proxy
- **PostgreSQL** - база данных
- **pgAdmin** - управление БД
- **DBeaver** - управление БД

### Предварительные требования
- Docker и Docker Compose
- Git
- 4+ GB RAM

### Установка и запуск

1. **Клонируйте репозиторий**
git clone <repository-url>
cd edupath-ai

2. Настройте переменные окружения
cp .env.example .env
# Отредактируйте .env файл под свои нужды

3. Запустите проект одной командой
docker-compose up -d

4. Дождитесь полной загрузки (около 30 секунд)

5. Откройте приложение
Frontend: http://localhost
pgAdmin: http://localhost:5050 (admin@admin.com / admin)

6. Сгенерируйте тестовые данные
curl -X POST http://localhost/api/generate-data || http://localhost/api/generate-data

Готовый пользователь:
логин: qwe
пароль: qweqwe

edupath-ai/
├── backend/               # FastAPI приложение
│   ├── app/
│   │   ├── api/          # API эндпоинты
│   │   ├── core/         # Конфигурация
│   │   ├── models/       # SQLAlchemy модели
│   │   ├── schemas/      # Pydantic схемы
│   │   ├── services/     # Бизнес-логика
│   │   └── main.py       # Точка входа
│   ├── requirements.txt  # Python зависимости
│   └── Dockerfile        # Docker образ бэкенда
│
├── database/             # БД 
│
├── frontend/             # Vue.js приложение
│   ├── src/
│   │   ├── components/   # Vue компоненты
│   │   ├── views/        # Страницы
│   │   ├── stores/       # Pinia store
│   │   ├── router/       # Маршрутизация
│   │   └── services/     # API сервисы
│   ├── package.json      # NPM зависимости
│   └── Dockerfile        # Docker образ фронтенда
│
├── nginx/                # Nginx конфигурация
│   └── nginx.conf
│
├── docker-compose.yml    # Оркестрация сервисов
├── .env.example          # Пример переменных окружения
└── README.md             # Документация