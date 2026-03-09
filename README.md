docker-compose up -d
docker-compose up -d --build
docker-compose up -d frontend
docker-compose up -d backend  
docker-compose up -d db
docker-compose up -d --force-recreate
docker-compose start


start http://localhost:8000/swagger/          # ← MAIN API HUB (32x endpoints)
start http://localhost:8000/admin/            # Admin login: admin/admin123
start http://localhost:3000/                  # React dashboard


Admin Panel :-
username:- admin
email:- admin@example.com
password:- admin123
