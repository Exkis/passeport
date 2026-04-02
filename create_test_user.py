#!/usr/bin/env python
"""Create test user accounts for demonstration."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'passport_project.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import Profile

# Test data
test_user = {
    'username': 'jean.dupont',
    'email': 'jean.dupont@example.com',
    'first_name': 'Jean',
    'last_name': 'Dupont',
    'password': 'TestPass123!',
}

print('=' * 70)
print('CRÉATION DE COMPTE DE TEST')
print('=' * 70)

# Check if user already exists
if User.objects.filter(username=test_user['username']).exists():
    print(f'✓ L\'utilisateur "{test_user["username"]}" existe déjà')
    user = User.objects.get(username=test_user['username'])
else:
    # Create the user
    user = User.objects.create_user(
        username=test_user['username'],
        email=test_user['email'],
        first_name=test_user['first_name'],
        last_name=test_user['last_name'],
        password=test_user['password']
    )
    print(f'✓ Utilisateur créé avec succès : {test_user["username"]}')

# Update profile if exists
profile, created = Profile.objects.get_or_create(user=user)
profile.phone = '+221771234567'
profile.national_id_number = '123456789'
profile.save()

print('=' * 70)
print('IDENTIFIANTS DE CONNEXION - COMPTE DEMANDEUR')
print('=' * 70)
print(f'Nom d\'utilisateur : {test_user["username"]}')
print(f'Mot de passe      : {test_user["password"]}')
print(f'Email             : {test_user["email"]}')
print(f'Prénom            : {test_user["first_name"]}')
print(f'Nom               : {test_user["last_name"]}')
print(f'Téléphone         : +221771234567')
print(f'N° d\'identité    : 123456789')
print('=' * 70)
print('URL DE CONNEXION')
print('=' * 70)
print('Tableau de bord : http://127.0.0.1:8000/')
print('Connexion      : http://127.0.0.1:8000/comptes/connexion/')
print('=' * 70)
