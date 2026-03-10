from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import auth, users, materials
from .core.database import engine, Base

# Создаем таблицы в базе данных
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Educational Platform API", version="1.0.0")

# Настройка CORS - РАСШИРЕННАЯ ВЕРСИЯ
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Ваш текущий фронтенд
        "http://localhost:5174",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Разрешаем все методы (GET, POST, PUT, DELETE и т.д.)
    allow_headers=["*"],  # Разрешаем все заголовки
    expose_headers=["*"],
)

# Подключаем роутеры
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(materials.router)

@app.get("/")
async def root():
    return {"message": "Educational Platform API", "version": "1.0.0"}

@app.get("/generate-data")
@app.post("/generate-data")
async def generate_data():
    """Эндпоинт для генерации тестовых данных"""
    from .core.database import SessionLocal
    from .services.data_generator import DataGenerator
    db = SessionLocal()
    try:
        generator = DataGenerator()
        result = generator.generate_all(db)
        return result
    except Exception as e:
        return {"error": str(e)}
    finally:
        db.close()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}