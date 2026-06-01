### Login

```bash
    ssh -i "my_key.pem/path" ubuntu@Public_IPv4_address
```
### Navigation

```bash
pwd        # Pokazuje pełną aktualną ścieżkę (np. /home/ubuntu)
cd ~       # Powrót do folderu głównego użytkownika
cd ..      # Cofnięcie się o jeden folder wyżej
ls -la     # Wyświetla WSZYSTKIE(ukryte) pliki i foldery
```

### Python && Enviroment

```bash
python3 -m venv .venv        # Tworzy nowy folder .venv z czystym środowiskiem
source .venv/bin/activate    # Włącza środowisko
deactivate                   # Wyłącza środowisko
```

### Nano Editor

```bash
sudo nano sciezka/do/pliku   # Otwiera plik jako administrator (sudo)
```

### Systemd - Proxy
Zawsze tworzy się w folderze `/etc/systemd/system/`
```bash
sudo systemctl daemon-reload      # Załaduj nową konfigurację
sudo systemctl start nazwa        # Uruchom aplikację
sudo systemctl enable nazwa       # Uruchamiaj ją automatycznie, gdy serwer wstanie po restarcie
```

```bash
sudo systemctl status nazwa       # Sprawdza (active running)
sudo systemctl restart nazwa      # Resetuje aplikację (np po zmianie pliku)
sudo systemctl stop nazwa         # Zatrzymuje aplikację

sudo journalctl -u nazwa -n 50 --no-pager   #Wyświetla ostatnie 50 błędów z logów aplikacji
```

### Proxy

```bash
sudo nginx -t                     # Testuje, czy nie zrobiłeś literówki (szukaj "syntax is ok")
sudo systemctl restart nginx      # Resetuje recepcjonistę, żeby wczytał nowe zasady
```

### PostgreSQL

```bash
sudo -i -u postgres psql   

\c nazwa_bazy              # Podłącz się do konkretnej bazy (np. \c recruitment_db)
\dt                        # Pokaż listę wszystkich tabel
SELECT * FROM users;       # Wyświetl wszystkie wpisy z tabeli users
\q                         # Wyjdź z bazy z powrotem do terminala Linuksa
```