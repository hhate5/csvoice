"""
Подключение к базе данных
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager
import config
from .models import Base


# Создаем движок базы данных
engine = create_engine(
    config.DATABASE_URL,
    echo=False,  # Установите True для отладки SQL запросов
    connect_args={"check_same_thread": False} if "sqlite" in config.DATABASE_URL else {}
)

# Создаем фабрику сессий
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """
    Инициализация базы данных - создание всех таблиц
    """
    Base.metadata.create_all(bind=engine)
    print("✅ База данных инициализирована")


@contextmanager
def get_session() -> Session:
    """
    Context manager для работы с сессией БД
    
    Использование:
        with get_session() as session:
            user = session.query(VoiceSample).filter_by(user_id=123).first()
    """
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def get_active_voice_sample(user_id: int) -> 'VoiceSample':
    """
    Получить активный образец голоса пользователя
    """
    with get_session() as session:
        sample = session.query(Base.registry._class_registry['VoiceSample'])\
            .filter_by(user_id=user_id, is_active=True)\
            .first()
        if sample:
            # Detach from session
            session.expunge(sample)
        return sample


def get_all_voice_samples(user_id: int):
    """
    Получить все образцы голоса пользователя
    """
    with get_session() as session:
        samples = session.query(Base.registry._class_registry['VoiceSample'])\
            .filter_by(user_id=user_id)\
            .order_by(Base.registry._class_registry['VoiceSample'].created_at.desc())\
            .all()
        # Detach from session
        for sample in samples:
            session.expunge(sample)
        return samples
