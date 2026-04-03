from App import celery, get_db_connection

@celery.task
def insert_user_task(first_name, last_name):
    print(f"Celery: Zapisuję {first_name} {last_name} do bazy...")
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (first_name, last_name) VALUES (%s, %s);",
            (first_name, last_name)
        )
        conn.commit()
        print("Celery: Zapis zakończony sukcesem!")
        return f"Celery: Użytkownik {first_name} {last_name} zapisany do bazy."
    except Exception as e:
        conn.rollback()
        print(f"Celery BŁĄD: {e}")
        raise Exception(f"Celery BŁĄD: {e}")
    finally:
        cursor.close()
        conn.close()