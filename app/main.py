from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .database import Base, engine
from .routers import health, messages, memory

# Автосоздание таблиц при старте (SQLite + бесплатный хостинг)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="HYBRID AI — Backend + Memory System",
    version="1.0.0",
    description="Модуль истории диалогов и долговременной памяти. Совместим с внешним HYBRID Core.",
)

# CORS — чтобы Web-интерфейс мог обращаться с любого домена.
# Для продакшена сузь origins до конкретных.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Единый обработчик необработанных ошибок
@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Внутренняя ошибка сервера", "error": str(exc)},
    )

app.include_router(health.router)
app.include_router(messages.router)
app.include_router(memory.router)


@app.get("/")
def root():
    return {
        "service": "HYBRID AI Backend",
        "version": "1.0.0",
        "docs": "/docs",
    }