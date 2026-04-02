#!/usr/bin/env python
"""Create a superuser admin account."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'passport_project.settings')
django.setup()

from django.contrib.auth.models import User

# Check if admin user exists
if not User.objects.filter(username='admin').exists():
    # Create the superuser
    User.objects.create_superuser('admin', 'admin@mae.sn', 'admin123')
    print('✓ Administrateur créé avec succès')
    print('=' * 50)
    print('Identifiants de connexion :')
    print('=' * 50)
    print('Nom d\'utilisateur : admin')
    print('Mot de passe : admin123')
    print('Email : admin@mae.sn')
    print('=' * 50)
    print('URL d\'accès : http://127.0.0.1:8000/admin/')
    print('=' * 50)
else:
    # Admin already exists
    user = User.objects.get(username='admin')
    print('✓ Un administrateur avec le nom "admin" existe déjà')
    print('=' * 50)
    print('Identifiants de connexion :')
    print('=' * 50)
    print('Nom d\'utilisateur : admin')
    print('Email : ' + user.email)
    print('=' * 50)
    print('URL d\'accès : http://127.0.0.1:8000/admin/')
    print('=' * 50)
    print('Remarque : Mot de passe réinitialisé à "admin123"')
    # Reset password to admin123
    user.set_password('admin123')
    user.save()
    print('✓ Mot de passe réinitialisé à "admin123"')
