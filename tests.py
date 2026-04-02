"""
Tests automatisés pour le système de passeport DRC
"""
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.files.uploadedfile import SimpleUploadedFile
from datetime import date, timedelta

from applications.models import PassportApplication
from processing.models import ApplicationActionHistory, WithdrawalAppointment
from processing.email_utils import send_passport_ready_email
from processing.pdf_utils import generate_passport_certificate


class PassportApplicationTestCase(TestCase):
    """Tests pour les demandes de passeport."""
    
    def setUp(self):
        """Configuration des données de test."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
    
    def test_application_creation(self):
        """Test de création d'une demande."""
        application = PassportApplication.objects.create(
            applicant=self.user,
            first_name='Jean',
            last_name='Dupont',
            birth_date=date(1990, 1, 1),
            place_of_birth='Kinshasa',
            nationality='Congolaise',
            phone='+243811234567',
            email='jean@example.com',
            address='123 Rue Test',
            passport_type='ordinaire'
        )
        
        self.assertEqual(application.status, 'brouillon')
        self.assertEqual(application.first_name, 'Jean')
        self.assertEqual(application.last_name, 'Dupont')
    
    def test_passport_number_generation(self):
        """Test de génération du numéro de passeport."""
        from processing.views import _generate_passport_number
        
        number = _generate_passport_number()
        self.assertTrue(number.startswith('RDC'))
        self.assertEqual(len(number), 14)  # RDC + année + 7 chiffres
    
    def test_workflow_transitions(self):
        """Test des transitions du workflow."""
        application = PassportApplication.objects.create(
            applicant=self.user,
            first_name='Marie',
            last_name='Kabila',
            birth_date=date(1985, 1, 1),
            place_of_birth='Lubumbashi',
            nationality='Congolaise',
            phone='+243822345678',
            email='marie@example.com',
            address='456 Avenue Test',
            passport_type='ordinaire'
        )
        
        # Soumission
        application.status = 'soumise'
        application.save()
        self.assertEqual(application.status, 'soumise')
        
        # Validation documents
        application.status = 'documents_valides'
        application.save()
        self.assertEqual(application.status, 'documents_valides')
        
        # Génération numéro
        application.passport_number = 'RDC2024000123456'
        application.issued_date = date.today()
        application.expiry_date = date.today() + timedelta(days=3650)
        application.status = 'numero_genere'
        application.save()
        self.assertEqual(application.status, 'numero_genere')
        
        # Prêt pour retrait
        application.retrait_ville = 'kinshasa'
        application.status = 'pret'
        application.save()
        self.assertEqual(application.status, 'pret')

    def test_wizard_flow_until_payment(self):
        self.client.login(username='testuser', password='testpass123')

        # Etape 1
        response = self.client.post('/applications/nouvelle/etape-1/', {
            'first_name': 'Jean',
            'last_name': 'Dupont',
            'birth_date': '1990-01-01',
            'place_of_birth': 'Kinshasa',
            'nationality': 'Congolaise',
            'address': '123 Rue Test',
            'phone': '+243811234567',
            'email': 'jean@example.com',
        })
        self.assertEqual(response.status_code, 302)

        # Etape 2
        response = self.client.post('/applications/nouvelle/etape-2/', {
            'passport_type': 'ordinaire',
        })
        self.assertEqual(response.status_code, 302)

        # Etape 3
        files = {
            'photo': SimpleUploadedFile('photo.jpg', b'test-image-content', content_type='image/jpeg'),
            'cni': SimpleUploadedFile('cni.pdf', b'test-cni-content', content_type='application/pdf'),
        }
        response = self.client.post('/applications/nouvelle/etape-3/', files)
        self.assertEqual(response.status_code, 302)

        # Etape 4
        response = self.client.post('/applications/nouvelle/etape-4/', {
            'confirm_payment': 'on',
        })
        self.assertEqual(response.status_code, 302)

        # Etape 5
        response = self.client.post('/applications/nouvelle/etape-5/')
        self.assertEqual(response.status_code, 302)

        application = PassportApplication.objects.get(applicant=self.user)
        self.assertEqual(application.status, 'soumise')
        self.assertEqual(application.payment_status, 'paye')


class EmailTestCase(TestCase):
    """Tests pour les emails."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.application = PassportApplication.objects.create(
            applicant=self.user,
            first_name='Jean',
            last_name='Dupont',
            birth_date=date(1990, 1, 1),
            place_of_birth='Kinshasa',
            nationality='Congolaise',
            phone='+243811234567',
            email='jean@example.com',
            address='123 Rue Test',
            passport_type='ordinaire',
            status='pret',
            passport_number='RDC2024000123456',
            issued_date=date.today(),
            expiry_date=date.today() + timedelta(days=3650),
            retrait_ville='kinshasa'
        )
    
    def test_passport_ready_email(self):
        """Test d'envoi d'email pour passeport prêt."""
        # En mode test, l'email est simulé
        result = send_passport_ready_email(self.application)
        # En développement avec console backend, cela devrait réussir
        self.assertTrue(result)


class PDFTestCase(TestCase):
    """Tests pour la génération PDF."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.application = PassportApplication.objects.create(
            applicant=self.user,
            first_name='Jean',
            last_name='Dupont',
            birth_date=date(1990, 1, 1),
            place_of_birth='Kinshasa',
            nationality='Congolaise',
            phone='+243811234567',
            email='jean@example.com',
            address='123 Rue Test',
            passport_type='ordinaire',
            status='pret',
            passport_number='RDC2024000123456',
            issued_date=date.today(),
            expiry_date=date.today() + timedelta(days=3650),
            retrait_ville='kinshasa'
        )
    
    def test_passport_certificate_pdf(self):
        """Test de génération du certificat PDF."""
        pdf_buffer = generate_passport_certificate(self.application)
        self.assertIsNotNone(pdf_buffer)
        # Vérifier que c'est un objet BytesIO
        self.assertTrue(hasattr(pdf_buffer, 'getvalue'))


class AppointmentTestCase(TestCase):
    """Tests pour les rendez-vous."""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.application = PassportApplication.objects.create(
            applicant=self.user,
            first_name='Jean',
            last_name='Dupont',
            birth_date=date(1990, 1, 1),
            place_of_birth='Kinshasa',
            nationality='Congolaise',
            phone='+243811234567',
            email='jean@example.com',
            address='123 Rue Test',
            passport_type='ordinaire',
            status='pret',
            passport_number='RDC2024000123456',
            issued_date=date.today(),
            expiry_date=date.today() + timedelta(days=3650),
            retrait_ville='kinshasa'
        )
    
    def test_appointment_creation(self):
        """Test de création d'un rendez-vous."""
        appointment = WithdrawalAppointment.objects.create(
            application=self.application,
            appointment_date=date.today() + timedelta(days=7),
            appointment_time='10:00',
            location='kinshasa'
        )
        
        self.assertEqual(appointment.status, 'confirmed')
        self.assertEqual(appointment.location, 'kinshasa')
        self.assertFalse(appointment.confirmed_by_applicant)
    
    def test_appointment_time_slots(self):
        """Test que les créneaux horaires sont valides."""
        valid_times = [slot[0] for slot in WithdrawalAppointment.TIME_SLOTS]
        
        for time_slot in valid_times:
            appointment = WithdrawalAppointment.objects.create(
                application=self.application,
                appointment_date=date.today() + timedelta(days=7),
                appointment_time=time_slot,
                location='kinshasa'
            )
            self.assertEqual(appointment.appointment_time, time_slot)
            appointment.delete()


class IntegrationTestCase(TestCase):
    """Tests d'intégration complets."""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
    
    def test_complete_workflow(self):
        """Test du workflow complet."""
        # Création de la demande
        application = PassportApplication.objects.create(
            applicant=self.user,
            first_name='Jean',
            last_name='Dupont',
            birth_date=date(1990, 1, 1),
            place_of_birth='Kinshasa',
            nationality='Congolaise',
            phone='+243811234567',
            email='jean@example.com',
            address='123 Rue Test',
            passport_type='ordinaire'
        )
        
        # Simulation du workflow complet
        steps = [
            ('soumise', 'Soumise'),
            ('en_cours', 'En cours de traitement'),
            ('documents_valides', 'Documents validés'),
            ('numero_genere', 'Numéro généré'),
            ('impression', 'En cours d\'impression'),
            ('pret', 'Prêt pour retrait'),
            ('retire', 'Retiré'),
        ]
        
        for status_code, status_display in steps:
            application.status = status_code
            application.save()
            self.assertEqual(application.get_status_display(), status_display)
            self.assertEqual(application.status, status_code)
    
    def test_admin_access(self):
        """Test d'accès administrateur."""
        # Connexion admin
        self.client.login(username='admin', password='admin123')
        
        # Accès à la file de traitement
        response = self.client.get('/traitement/file/')
        self.assertEqual(response.status_code, 200)
        
        # Accès aux rapports
        response = self.client.get('/traitement/rapports/')
        self.assertEqual(response.status_code, 200)
    
    def test_user_access(self):
        """Test d'accès utilisateur normal."""
        # Connexion utilisateur
        self.client.login(username='testuser', password='testpass123')
        
        # Accès au tableau de bord
        response = self.client.get('/tableau-de-bord/')
        self.assertEqual(response.status_code, 200)
        
        # Tentative d'accès à l'administration (devrait échouer)
        response = self.client.get('/traitement/file/')
        self.assertEqual(response.status_code, 302)  # Redirection vers login
