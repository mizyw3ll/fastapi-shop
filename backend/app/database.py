from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

# подключение к бд
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False},
)

# штампуем сессии
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    # попытка передачи сессии
    try:
        yield db

    # закрываем сессию
    finally:
        db.close()

        
# инициализируем созданное подлкючение к бд
def init_db():
    Base.metadata.create_all(bind=engine)