import psycopg2
from contextlib import contextmanager
import logging
from config import Config

logger = logging.getLogger(__name__)

@contextmanager
def get_db_cursor():

    conn = psycopg2.connect(
        host=Config.DB_HOST,
        database=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD
    )
    cursor = conn.cursor()
    try:
        yield cursor
        conn.commit() 
    except Exception as e:
        conn.rollback() 
        logger.error(f"Błąd operacji bazodanowej: {e}")
        raise e
    finally:
        cursor.close()
        conn.close()

def init_db():
    try:
        with get_db_cursor() as cursor:
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    first_name VARCHAR(50) NOT NULL,
                    last_name VARCHAR(50) NOT NULL
                );
            ''')
        logger.info("Baza danych zaktualizowana (tabela users jest gotowa).")
    except Exception as e:
        logger.error(f"Krytyczny błąd podczas inicjalizacji bazy: {e}")