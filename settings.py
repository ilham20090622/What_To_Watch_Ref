import os
from dotenv import load_dotenv

load_dotenv()


class Config(object):
    SQLALCHEMY_DATABASE_URI = 'sqlite:///db.sqlite3'
    # Теперь ключ берется из переменной окружения.
    # Если вдруг .env не загрузится,
    # сработает значение по умолчанию ('default_secret_key')
    SECRET_KEY = os.getenv('SECRET_KEY', 'default_secret_key')
