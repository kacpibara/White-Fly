from flask import Blueprint, jsonify, request, render_template
from pydantic import ValidationError
import logging

from database import get_db_cursor
from schemas import UserCreate

logger = logging.getLogger(__name__)

main_bp = Blueprint('main', __name__)

@main_bp.route('/sync')
def index():
    return render_template('index_sync.html')

@main_bp.route('/submit_sync', methods=['POST'])
def handle_form():
    data = request.form.to_dict()
    
    try:
        user = UserCreate(**data)
    except ValidationError as e:
        return jsonify(e.errors()), 422

    try:
        with get_db_cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (first_name, last_name) VALUES (%s, %s);",
                (user.first_name, user.last_name)
            )
        
        logger.info(f"API Sync: Zapisano {user.first_name} {user.last_name}")
        return jsonify({"status": "success", "message": "API Sync: Zapisano!"})
    
    except Exception as e:
        logger.error(f"Błąd zapisu sync: {e}")
        return jsonify({"status": "error", "message": "Wystąpil bląd serwera."}), 500

@main_bp.route('/async')
def async_index():
    return render_template('index_async.html')

@main_bp.route('/submit_async', methods=['POST'])
def handle_form_async():
    data = request.form.to_dict()
    
    try:
        user = UserCreate(**data)
    except ValidationError as e:
        return jsonify(e.errors()), 422

    from tasks import insert_user_task
    
    insert_user_task.delay(user.first_name, user.last_name)
    logger.info(f"API Async: Wyslano zadanie dla {user.first_name} {user.last_name} do Redis")
    
    return jsonify({"status": "success", "message": "API Async: Wyslano do kolejki Celery!"})