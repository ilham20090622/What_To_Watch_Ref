from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .settings import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Импортируем модули, чтобы зарегистрировать маршруты и обработчики ошибок
# Порядок важен: сначала модели, потом views и т.д.
from .models import Opinion
from .forms import OpinionForm
from .views import *
from .error_handlers import *
from .cli_commands import *
