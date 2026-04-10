from flask import Flask
from celery import Celery
import logging

from config import Config
from database import init_db

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config.from_object(Config)

celery = Celery(app.name, broker=app.config['CELERY_BROKER_URL'])
celery.conf.update(app.config)

from routes import main_bp
app.register_blueprint(main_bp)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)