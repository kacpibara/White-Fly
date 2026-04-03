Żapytania Curl:

curl -X POST http://127.0.0.1:5000/api/user -H "Content-Type: application/json" -d '{"imie": "Jan", "nazwisko": "Kowalski"}'

Jak została stworzona baza danych

CREATE USER whitefly_user WITH PASSWORD 'secretpassword';

CREATE DATABASE recruitment_db OWNER whitefly_user;

GRANT ALL PRIVILEGES ON DATABASE recruitment_db TO whitefly_user;
