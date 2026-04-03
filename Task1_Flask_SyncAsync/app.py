from flask import Flask, jsonify, request, render_template
import psycopg2
from celery import Celery

app = Flask(__name__)

app.config['CELERY_BROKER_URL'] = 'redis://localhost:6379/0'
app.config['CELERY_RESULT_BACKEND'] = 'redis://localhost:6379/0'

celery = Celery(app.name, broker=app.config['CELERY_BROKER_URL'])
celery.conf.update(app.config)

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                first_name VARCHAR(50) NOT NULL,
                last_name VARCHAR(50) NOT NULL
            );
        ''')
        conn.commit()
        print("Baza danych zaktualizowana (tabela users jest gotowa).")
    except Exception as e:
        print(f"Błąd podczas inicjalizacji bazy: {e}")
    finally:
        cursor.close()
        conn.close()

def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        database="recruitment_db",
        user="whitefly_user",
        password="secretpassword"
    )

@app.route('/sync')
def index():
    return render_template('index_sync.html')

@app.route('/submit_sync', methods=['GET', 'POST'])
def handle_form():
    if request.method == 'POST':
        first_name = request.form.get('firstName')
        last_name = request.form.get('lastName')
        
        if first_name and last_name:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            try:
                cursor.execute(
                    "INSERT INTO users (first_name, last_name) VALUES (%s, %s);",
                    (first_name, last_name)
                )
                conn.commit()
            except Exception as e:
                conn.rollback()
                return jsonify({"status": "error", "message": str(e)}), 500
            finally:
                cursor.close()
                conn.close()

            return jsonify({
                "status": "saved to database",
                "first_name": first_name, 
                "last_name": last_name
            })
        else:
             return jsonify({"status": "error", "message": "Missing data"}), 400

@app.route('/async')
def async_index():
    return render_template('index_async.html')

@app.route('/submit_async', methods=['POST'])
def handle_form_async():
    first_name = request.form.get('firstName')
    last_name = request.form.get('lastName')
    
    if first_name and last_name:
        from tasks import insert_user_task
        insert_user_task.delay(first_name, last_name)
        
        return jsonify({
            "status": "Task sent to queue!",
            "message": "Data will be saved in background.",
            "data": {"first_name": first_name, "last_name": last_name}
        })
    
    return jsonify({"status": "error", "message": "Missing data"}), 400

if __name__ == '__main__':
    init_db()
    app.run(debug=True)