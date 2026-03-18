#!/bin/bash
set -e

echo "Starting Pokedex Application..."

cd backend
docker compose up -d
cd ..

if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate
pip install -r backend/requirements.txt --quiet

cd backend
python manage.py migrate
python manage.py shell -c "from pokemon_app.models import Pokemon; exec(open('./setup_data.py').read()) if not Pokemon.objects.exists() else print('Data already exists.')"

python manage.py runserver &
cd ..

cd frontend/pokemon
npm install --silent
npm run dev &
cd ../..

echo "All systems started."
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:5173"
