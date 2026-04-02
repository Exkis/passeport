#!/usr/bin/env python
"""
Script d'exécution des tests
"""
import os
import sys
import django
from pathlib import Path

# Configuration Django
BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'passport_project.settings')
django.setup()

# Import des tests
from tests import *

if __name__ == '__main__':
    import unittest

    # Charger tous les tests
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Ajouter les classes de test
    suite.addTests(loader.loadTestsFromTestCase(PassportApplicationTestCase))
    suite.addTests(loader.loadTestsFromTestCase(EmailTestCase))
    suite.addTests(loader.loadTestsFromTestCase(PDFTestCase))
    suite.addTests(loader.loadTestsFromTestCase(AppointmentTestCase))
    suite.addTests(loader.loadTestsFromTestCase(IntegrationTestCase))

    # Exécuter les tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print(f"\n{'='*50}")
    print("RÉSULTATS DES TESTS")
    print(f"{'='*50}")
    print(f"Tests exécutés: {result.testsRun}")
    print(f"Réussites: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Échecs: {len(result.failures)}")
    print(f"Erreurs: {len(result.errors)}")

    if result.failures:
        print(f"\nÉCHECS:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback}")

    if result.errors:
        print(f"\nERREURS:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback}")

    print(f"\n{'='*50}")
    if result.wasSuccessful():
        print("🎉 TOUS LES TESTS ONT RÉUSSI !")
    else:
        print("❌ CERTAINS TESTS ONT ÉCHOUÉ")
    print(f"{'='*50}")