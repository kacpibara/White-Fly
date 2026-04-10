import logging
from app import celery
from database import get_db_cursor

logger = logging.getLogger(__name__)

@celery.task
def insert_user_task(first_name, last_name):
    logger.info(f"Celery: Rozpoczynam zapis {first_name} {last_name} do bazy...")
    
    try:
        with get_db_cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (first_name, last_name) VALUES (%s, %s);",
                (first_name, last_name)
            )
        logger.info("Celery: Zapis zakonczony sukcesem!")
        return f"Uzytkownik {first_name} {last_name} pomyslnie zapisany."
    except Exception as e:
        logger.error(f"Celery napotkał BLĄD: {e}")
        raise Exception(f"Celery BLĄD: {e}")