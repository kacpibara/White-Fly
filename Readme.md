Niniejsze repozytorium zawiera realizację zadań rekrutacyjnych obejmujących budowę, konteneryzację, optymalizację oraz zabezpieczenie serwisów webowych opartych na frameworkach Flask i FastAPI.

---

### Zadania i Implementacja

#### Zadanie 1: Flask (Sync & Async)

Stworzono serwis we Flasku obsługujący dwa typy formularzy:

- Podejście Synchroniczne (/sync): 
    - Bezpośredni zapis do bazy danych PostgreSQL przy użyciu psycopg2.

- Podejście Asynchroniczne (/async): 
    - Wykorzystanie Celery i Redis. Serwer natychmiast zwraca odpowiedź o przyjęciu zadania, a proces zapisu odbywa się w tle przez Workera.

#### Zadanie 2: FastAPI & ORM

Migracja logiki do frameworka FastAPI z wykorzystaniem SQLAlchemy jako ORM. Zastosowano nowoczesne podejście z automatyczną walidacją danych przez Pydantic.

#### Infrastruktura i Testy Wydajnościowe

Infrastruktura i Testy Wydajnościowe
Aplikacje zostały wdrożone na serwerze AWS EC2 (Ubuntu 24.04). Konfiguracja proxy (Nginx) umożliwia inteligentne kierowanie ruchu na odpowiednie porty w zależności od endpointu.

Konsolidacja Usług:
Początkowo planowano użycie osobnego serwera ASGI dla części asynchronicznej Flaska, jednak w toku optymalizacji zdecydowano o wyłączeniu serwisu flask-asgi. Obecnie cała logika Flaska jest obsługiwana przez jeden, stabilny proces uWSGI, a asynchroniczność jest w pełni realizowana przez dedykowany system kolejkowy (Celery + Redis). Pozwoliło to na:

- Zmniejszenie zużycia zasobów (RAM/CPU) na instancji AWS.
- Uproszczenie konfiguracji Nginx (jeden port 8001 dla wszystkich tras Flaska).
- Stabilniejsze zarządzanie procesami przez systemd.

Mapowanie portów:

- Port 8000: FastAPI
    - http://13.61.151.169 
- Port 8001: Flask (uWSGI)
    - http://13.61.151.169/sync
    - http://13.61.151.169/async

![alt text](imgs/image-1.png)

(Serwis flask-asgi został celowo zdezaktywowany i usunięty na rzecz architektury uWSGI + Celery).

![alt text](imgs/image.png)


| Metoda | Średni czas odpowiedzi (avg) | Przepustowość (req/s) | Suma obsłużonych żądań | 
| :--- | :---: | ---: | ---: |
| Flask Sync | 321.94 ms | 59.94 req/s | 1846 |
| FastAPI (ORM Sync) | 54.24 ms | 89.17 req/s | 2724 |
| Flask Async (Celery)	| 50.81 ms	| 90.09 req/s	| 2750 |

![alt text](imgs/FlaskSync.png) 
![alt text](imgs/FlaskASync.png)
![alt text](imgs/FastApi.png)
#### Zadanie 4: Bezpieczeństwo (Anti-Bot System)
Wdrożono wielowarstwową ochronę formularza w aplikacji FastAPI:

Honeypot: Ukryte pole website. Jeśli zostanie wypełnione (przez bota), żądanie jest natychmiast odrzucane.

FingerprintJS: Unikalna identyfikacja przeglądarki. Implementacja limitu 3 rejestracji na minutę dla konkretnego "odcisku palca".

Rate Limiting (SlowAPI): Ograniczenie liczby zapytań z jednego adresu IP (max 5/min), chroniące przed atakami typu Brute Force.
