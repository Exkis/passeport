#!/usr/bin/env python
"""
Script pour créer des données de test pour le système de passeport DRC
"""
import os
import sys
import django
from datetime import date

# Configuration Django
sys.path.append(os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'passport_project.settings')
django.setup()

from django.contrib.auth.models import User
from applications.models import PassportApplication

def create_test_data():
    """Créer des données de test"""
    try:
        # Récupérer l'utilisateur de test
        test_user = User.objects.get(username='jean.dupont')
        print(f"Utilisateur trouvé: {test_user.username}")

        # Créer des demandes de test
        applications_data = [
            {
                'applicant': test_user,
                'first_name': 'Jean',
                'last_name': 'Dupont',
                'birth_date': date(1990, 5, 15),
                'place_of_birth': 'Kinshasa',
                'nationality': 'Congolaise',
                'phone': '+243811234567',
                'email': 'jean.dupont@example.com',
                'address': '123 Avenue de la Paix, Kinshasa',
                'passport_type': 'ordinaire',
                'status': 'soumise'
            },
            {
                'applicant': test_user,
                'first_name': 'Marie',
                'last_name': 'Kabila',
                'birth_date': date(1985, 3, 22),
                'place_of_birth': 'Lubumbashi',
                'nationality': 'Congolaise',
                'phone': '+243822345678',
                'email': 'marie.kabila@example.com',
                'address': '456 Boulevard du Peuple, Lubumbashi',
                'passport_type': 'ordinaire',
                'status': 'pret',
                'passport_number': 'RDC2024000123456',
                'issued_date': date.today(),
                'expiry_date': date.today().replace(year=date.today().year + 10),
                'retrait_ville': 'kinshasa'
            },
            {
                'applicant': test_user,
                'first_name': 'Joseph',
                'last_name': 'Tshisekedi',
                'birth_date': date(1975, 8, 10),
                'place_of_birth': 'Goma',
                'nationality': 'Congolaise',
                'phone': '+243833456789',
                'email': 'joseph.tshisekedi@example.com',
                'address': '789 Rue de l\'Indépendance, Goma',
                'passport_type': 'diplomatique',
                'status': 'retire',
                'passport_number': 'RDC2024000789012',
                'issued_date': date.today(),
                'expiry_date': date.today().replace(year=date.today().year + 10),
                'retrait_ville': 'goma',
                'retrait_date': date.today()
            }
        ]

        for data in applications_data:
            app, created = PassportApplication.objects.get_or_create(
                applicant=data['applicant'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                defaults=data
            )
            if created:
                print(f"✓ Demande créée: {app.first_name} {app.last_name} - Statut: {app.get_status_display()}")
            else:
                print(f"⚠ Demande existe déjà: {app.first_name} {app.last_name}")

        print("\n🎉 Données de test créées avec succès!")

    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    create_test_data()