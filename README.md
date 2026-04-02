# Application de gestion numérique des demandes de passeport

Cette application est une plateforme client-serveur basée sur **Django** pour la gestion des demandes de passeport au sein du **Ministère des Affaires Étrangères**.

Elle implémente plusieurs modules fonctionnels :

- **Module 1 : Gestion des comptes**
  - Inscription avec vérification d’identité (email + pièce jointe possible)
  - Connexion sécurisée
  - Gestion des profils
  - Réinitialisation de mot de passe (mécanisme Django)

- **Module 2 : Dépôt des demandes**
  - Formulaire de demande en 5 étapes :
    1. Informations personnelles
    2. Type de passeport (ordinaire / diplomatique / service)
    3. Upload des documents
    4. Paiement (état de paiement simulé)
    5. Confirmation

- **Module 3 : Traitement des dossiers**
  - File d’attente des demandes
  - Interface de vérification
  - Historique des actions
  - Décision (acceptation / rejet / motif)

- **Module 4 : Tableau de bord & notifications**
  - Tableau de bord personnalisé
  - Notifications in-app et email (backend console par défaut)
  - Statut en temps réel (rafraîchissement côté client)

- **Module 5 : Administration avancée**
  - Gestion des utilisateurs et des rôles
  - Paramétrage des délais de traitement
  - Rapports statistiques
  - Logs système

## Installation

1. Créez un environnement virtuel Python (recommandé) :

```bash
python -m venv venv
venv\Scripts\activate  # sous Windows
```

2. Installez les dépendances :

```bash
pip install -r requirements.txt
```

3. Initialisez la base de données :

```bash
python manage.py migrate
python manage.py createsuperuser
```

4. Lancez le serveur de développement :

```bash
python manage.py runserver
```

5. Accédez à l’application dans votre navigateur :

- Interface utilisateur : http://127.0.0.1:8000/
- Interface d’administration : http://127.0.0.1:8000/admin/

## Architecture

Le projet suit l’architecture **MVC** (façon Django : Models / Views / Templates) :

- **Models** : représentent les utilisateurs, profils, demandes de passeport, actions de traitement, notifications, paramètres, logs, etc.
- **Views (Controllers)** : contrôlent le flux métier (inscription, connexion, dépôt d’une demande, validation, prise de décision, génération de statistiques…).
- **Templates (Views côté présentation)** : gèrent l’affichage HTML avec un design moderne (Bootstrap).

Les principales applications Django prévues :

- `accounts` : gestion des comptes et profils.
- `applications` : dépôt et suivi des demandes de passeport.
- `processing` : traitement et décision sur les dossiers.
- `dashboard` : tableau de bord et notifications.
- `administration` : paramètres, rapports, logs.

Vous pouvez adapter cette structure selon vos besoins (sécurité renforcée, intégration paiement réel, SSO, etc.).

