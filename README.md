# Application de Gestion de Contacts

Une application mobile Flutter avec backend FastAPI pour gérer une liste de contacts. Cette application permet d'ajouter, consulter et supprimer des contacts avec une synchronisation en temps réel.

## Architecture

```
Application/
├── backend/ (FastAPI + SQLite)
│   ├── main.py              # Application FastAPI principale
│   ├── models.py            # Modèles SQLAlchemy et Pydantic
│   ├── database.py          # Configuration de la base de données
│   └── requirements.txt      # Dépendances Python
└── mobile/ (Flutter)
    ├── lib/
    │   ├── main.dart        # Point d'entrée de l'application
    │   ├── models/
    │   │   └── person.dart  # Modèle Person
    │   ├── services/
    │   │   └── api_service.dart  # Service de communication avec l'API
    │   └── screens/
    │       ├── home_screen.dart  # Écran d'affichage des contacts
    │       └── add_person_screen.dart  # Écran d'ajout de contact
    └── pubspec.yaml         # Dépendances Flutter
```

## Technologies Utilisées

### Backend
- **FastAPI** 0.104.1 - Framework web haute performance
- **SQLAlchemy** 2.0.23 - ORM pour la gestion de la base de données
- **SQLite** - Base de données légère
- **Uvicorn** 0.24.0 - Serveur ASGI
- **Pydantic** 2.5.0 - Validation des données

### Frontend
- **Flutter** 3.0.0+ - Framework pour développement mobile
- **Dart** 3.0.0+
- **http** 1.1.0 - Bibliothèque pour requêtes HTTP

## Installation et Démarrage

### Prérequis
- Python 3.8 ou supérieur
- Flutter 3.0.0 ou supérieur
- Android Studio/Emulator ou iOS Simulator (pour tester l'app mobile)
- Git

### Installation du Backend

1. **Créer l'environnement virtuel**
```bash
cd backend
python -m venv venv
```

2. **Activer l'environnement virtuel**

   Sur Windows :
   ```bash
   venv\Scripts\activate
   ```

   Sur macOS/Linux :
   ```bash
   source venv/bin/activate
   ```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Lancer le serveur**
```bash
python main.py
```

Le serveur démarre sur `http://localhost:8000`

Pour voir la documentation Swagger UI : `http://localhost:8000/docs`

### Installation de l'Application Mobile

1. **Naviguer dans le dossier mobile**
```bash
cd mobile
```

2. **Récupérer les dépendances**
```bash
flutter pub get
```

3. **Lancer l'application**
```bash
flutter run
```

**Note** : Assurez-vous que l'émulateur Android est en cours d'exécution ou qu'un appareil iOS est connecté.

## API Endpoints

### 1. Ajouter un contact
```
POST /personnes
Content-Type: application/json

{
  "nom": "Dupont",
  "prenom": "Jean",
  "telephone": "+33612345678"
}

Response (200):
{
  "id": 1,
  "nom": "Dupont",
  "prenom": "Jean",
  "telephone": "+33612345678"
}
```

### 2. Lister tous les contacts
```
GET /personnes

Response (200):
[
  {
    "id": 1,
    "nom": "Dupont",
    "prenom": "Jean",
    "telephone": "+33612345678"
  },
  {
    "id": 2,
    "nom": "Martin",
    "prenom": "Marie",
    "telephone": "+33687654321"
  }
]
```

### 3. Récupérer un contact par ID
```
GET /personnes/{id}

Response (200):
{
  "id": 1,
  "nom": "Dupont",
  "prenom": "Jean",
  "telephone": "+33612345678"
}

Response (404):
{
  "detail": "Personne non trouvée"
}
```

### 4. Supprimer un contact
```
DELETE /personnes/{id}

Response (200):
{
  "message": "Personne supprimée avec succès"
}

Response (404):
{
  "detail": "Personne non trouvée"
}
```

## Validation des Données

### Backend
- **Nom** : Chaîne non vide
- **Prénom** : Chaîne non vide
- **Téléphone** : 
  - Chaîne non vide
  - Unique (pas de doublons)
  - Format : chiffres et symboles + uniquement

### Frontend
- **Prénom** : Validation du champ non vide
- **Nom** : Validation du champ non vide
- **Téléphone** : 
  - Validation du champ non vide
  - Format : `^[0-9+]+$` (chiffres et +)

## Fonctionnalités Principales

### Écran d'Accueil (HomeScreen)
✅ Afficher la liste des contacts sous forme de ListView
✅ Glisser pour supprimer un contact (Dismissible) avec confirmation
✅ Bouton flottant pour ajouter un nouveau contact
✅ Indicateur de chargement pendant les requêtes réseau
✅ Message si aucun contact n'existe
✅ CircleAvatar avec la première lettre du prénom

### Écran d'Ajout (AddPersonScreen)
✅ Formulaire avec validation locale
✅ Champs pour nom, prénom et téléphone
✅ Bouton de soumission
✅ Gestion des erreurs du serveur (affichage du message d'erreur)
✅ Indicateur de chargement pendant la soumission

## Configuration CORS

Le backend FastAPI accepte toutes les origines CORS pour permettre les requêtes depuis Flutter :
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Gestion de l'URL API

### Pour l'émulateur Android
L'URL utilisée est : `http://10.0.2.2:8000`
- `10.0.2.2` est l'alias pour accéder à l'hôte depuis l'émulateur

### Pour un appareil physique
Remplacer `10.0.2.2` par l'adresse IP de votre machine :
```dart
static const String baseUrl = 'http://YOUR_IP:8000';
```

## Structure de la Base de Données

### Table `persons`
```sql
CREATE TABLE persons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom VARCHAR NOT NULL,
    prenom VARCHAR NOT NULL,
    telephone VARCHAR NOT NULL UNIQUE
);
```

## Scénarios de Test

### 1. Ajout d'un contact valide
1. Cliquer sur le bouton flottant (+)
2. Remplir les champs : Prénom, Nom, Téléphone
3. Cliquer sur "Ajouter"
4. Vérifier que le contact apparaît dans la liste

### 2. Tentative d'ajout avec numéro dupliqué
1. Ajouter un contact avec un numéro unique
2. Essayer d'ajouter un autre contact avec le même numéro
3. Vérifier l'affichage du message d'erreur

### 3. Affichage de la liste des contacts
1. Lancer l'application
2. Vérifier que tous les contacts s'affichent correctement
3. Vérifier le format d'affichage (Prénom Nom + Téléphone)

### 4. Suppression d'un contact
1. Glisser un contact vers la gauche
2. Cliquer sur "Supprimer" dans la confirmation
3. Vérifier que le contact disparaît de la liste

### 5. Gestion du cas "liste vide"
1. Supprimer tous les contacts
2. Vérifier que le message "Aucun contact trouvé" s'affiche

## Gestion des Erreurs

### Backend
- **400 Bad Request** : Numéro de téléphone en doublon
- **404 Not Found** : Contact inexistant
- **422 Unprocessable Entity** : Données invalides (FastAPI)

### Frontend
- Affichage de dialogs d'erreur avec le message du serveur
- Gestion des erreurs réseau
- SnackBars de succès après une action

## Dépannage

### Le serveur FastAPI ne démarre pas
```bash
# Vérifier que le port 8000 n'est pas utilisé
# Vérifier que toutes les dépendances sont installées
pip install -r requirements.txt
```

### L'application Flutter ne peut pas se connecter à l'API
- Vérifier que le serveur FastAPI est en cours d'exécution
- Vérifier l'URL API dans `api_service.dart`
- Pour l'émulateur : utiliser `10.0.2.2` au lieu de `localhost`
- Pour un appareil : utiliser l'adresse IP de votre machine

### Les champs du formulaire restent vides après l'ajout
- L'écran se ferme automatiquement après un ajout réussi
- Pour un test manuel, modifier `AddPersonScreen` pour garder l'écran ouvert

## Notes de Développement

### Choix Techniques
1. **FastAPI** : Performance excellente, documentation automatique, validation native
2. **SQLAlchemy** : ORM robuste, migrations faciles, syntaxe claire
3. **Flutter** : Cross-platform, performance native, écosystème riche
4. **SQLite** : Légère, parfaite pour les applications mobiles, pas de serveur

### Améliorations Futures
- Authentification utilisateur
- Édition de contacts existants
- Recherche/filtrage de contacts
- Synchronisation hors ligne avec Hive ou provider
- Tests unitaires et d'intégration
- Gestion des photos de contact
- Groupes de contacts

## Auteur
TP - Développement d'une Application Mobile / FastAPI de Gestion de Contacts

## Licence
Open Source

---

**Dernière mise à jour** : Janvier 2026
