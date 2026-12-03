#!/bin/sh
echo "Making migrations and migrating the database."
python manage.py makemigrations --noinput
python manage.py migrate --noinput
python manage.py collectstatic --noinput

python manage.py shell -c "
from django.contrib.auth.models import User
u, _ = User.objects.get_or_create(username='root', defaults={'email': 'root@bestcars.com', 'first_name': 'Root', 'last_name': 'Admin', 'is_staff': True, 'is_superuser': True})
u.set_password('root1234')
u.save()
"

python local_dealers_api.py &
python -c "import sys; sys.path.insert(0, '/app/djangoapp/microservices'); from app import app; app.run(host='127.0.0.1', port=5050, debug=False)" &

exec "$@"
