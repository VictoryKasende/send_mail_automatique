# 📧 Send Mail Automatique

Un projet Python pour l'envoi automatique d'emails avec support des templates et envoi en masse.

## 🚀 Fonctionnalités

- ✉️ Envoi d'emails simples (texte et HTML)
- 📎 Support des pièces jointes
- 📋 Envoi en masse à partir de fichiers CSV
- 🎨 Templates personnalisables avec variables
- 🔒 Gestion sécurisée des credentials
- 📝 Logging complet des opérations
- 🌐 Support de multiples fournisseurs SMTP

## 📋 Prérequis

- Python 3.7+
- Un compte email avec accès SMTP
- Pour Gmail: un mot de passe d'application (voir configuration)

## 🛠️ Installation

1. Clonez ou téléchargez ce projet
2. Installez les dépendances :

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### 1. Configuration des credentials

Copiez le fichier de configuration d'exemple :

```bash
cp .env.example .env
```

Éditez le fichier `.env` avec vos vraies valeurs :

```env
# Configuration SMTP
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Identifiants email
EMAIL_ADDRESS=votre_email@gmail.com
EMAIL_PASSWORD=votre_mot_de_passe_application
```

### 2. Configuration Gmail

Pour utiliser Gmail, vous devez créer un mot de passe d'application :

1. Activez la vérification en 2 étapes sur votre compte Google
2. Allez dans [Paramètres de sécurité Google](https://myaccount.google.com/security)
3. Cliquez sur "Mots de passe d'application"
4. Sélectionnez "Autre" et donnez un nom (ex: "Script Email")
5. Utilisez le mot de passe généré dans votre fichier `.env`

### 3. Autres fournisseurs

#### Outlook/Hotmail
```env
SMTP_SERVER=smtp.office365.com
SMTP_PORT=587
```

#### Yahoo
```env
SMTP_SERVER=smtp.mail.yahoo.com
SMTP_PORT=587
```

#### Orange
```env
SMTP_SERVER=smtp.orange.fr
SMTP_PORT=587
```

## 📖 Utilisation

### Envoi d'email simple

```python
from send_email import EmailSender, charger_configuration

# Chargement de la configuration
config = charger_configuration()

# Création de l'instance
sender = EmailSender(
    smtp_server=config['smtp_server'],
    port=config['port'],
    email=config['email'],
    password=config['password']
)

# Envoi d'un email
sender.send_email(
    destinataires=["destinataire@example.com"],
    sujet="Test d'envoi",
    corps_text="Bonjour, ceci est un test!",
    corps_html="<h1>Bonjour</h1><p>Ceci est un <b>test</b>!</p>"
)
```

### Envoi en masse

1. Créez un fichier CSV avec vos destinataires :

```csv
email,nom,prenom,entreprise
john@example.com,Doe,John,Entreprise A
jane@example.com,Smith,Jane,Entreprise B
```

2. Exécutez le script d'envoi en masse :

```bash
python send_email_masse.py
```

## 📁 Structure du projet

```
send_mail_automatique/
├── send_email.py              # Script principal d'envoi
├── send_email_masse.py        # Script d'envoi en masse
├── requirements.txt           # Dépendances Python
├── .env.example              # Configuration d'exemple
├── README.md                 # Ce fichier
├── .github/
│   └── copilot-instructions.md # Instructions pour Copilot
└── logs/
    └── email_log.log         # Fichiers de logs (créé automatiquement)
```

## 🔧 Scripts disponibles

### `send_email.py`
Script principal pour l'envoi d'emails simples avec toutes les fonctionnalités de base.

**Utilisation :**
```bash
python send_email.py
```

### `send_email_masse.py`
Script pour l'envoi en masse avec templates personnalisables.

**Utilisation :**
```bash
python send_email_masse.py
```

## 📝 Templates et personnalisation

Les templates supportent les variables entre accolades :

```python
sujet_template = "Bonjour {prenom} - Votre commande"
corps_template = """
Bonjour {prenom} {nom},

Merci pour votre commande chez {entreprise}.

Cordialement
"""
```

Variables disponibles selon votre fichier CSV :
- `{nom}` : Nom du destinataire
- `{prenom}` : Prénom du destinataire
- `{email}` : Email du destinataire
- `{entreprise}` : Entreprise du destinataire
- Toute autre colonne de votre CSV

## 🔒 Sécurité

### Bonnes pratiques

1. **Ne jamais commiter le fichier `.env`** - Il est dans `.gitignore`
2. **Utiliser des mots de passe d'application** plutôt que vos vrais mots de passe
3. **Limiter les permissions** de votre compte email si possible
4. **Tester d'abord** avec un petit nombre de destinataires

### Variables d'environnement

Vous pouvez aussi définir les variables directement dans votre système :

```bash
export EMAIL_ADDRESS="votre_email@gmail.com"
export EMAIL_PASSWORD="votre_mot_de_passe_application"
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
```

## 📊 Logs et monitoring

Les logs sont automatiquement créés dans :
- Console (affichage en temps réel)
- Fichier `email_log.log` (historique complet)

Format des logs :
```
2025-08-01 10:30:15,123 - INFO - Email envoyé avec succès à 1 destinataire(s)
2025-08-01 10:30:16,456 - ERROR - Erreur lors de l'envoi: Authentication failed
```

## 🚨 Dépannage

### Erreurs courantes

#### "Authentication failed"
- Vérifiez votre email et mot de passe
- Pour Gmail, assurez-vous d'utiliser un mot de passe d'application
- Vérifiez que la vérification en 2 étapes est activée

#### "Connection refused"
- Vérifiez le serveur SMTP et le port
- Vérifiez votre connexion internet
- Certains FAI bloquent les ports SMTP

#### "Sender address rejected"
- L'adresse expéditeur doit correspondre à votre compte
- Vérifiez la syntaxe de votre adresse email

### Tester la configuration

```bash
# Test simple de la configuration
python -c "from send_email import charger_configuration; print('✅ Configuration OK')"
```

## 🔄 Développement

### Ajouter de nouvelles fonctionnalités

1. Modifiez `send_email.py` pour les fonctionnalités de base
2. Modifiez `send_email_masse.py` pour l'envoi en masse
3. Testez avec un petit nombre de destinataires
4. Mettez à jour cette documentation

### Tests

```bash
# Test de l'envoi simple
python send_email.py

# Test de l'envoi en masse (avec le fichier d'exemple)
python send_email_masse.py
```

## 📄 Licence

Ce projet est libre d'utilisation pour des projets personnels et commerciaux.

## 👥 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer de nouvelles fonctionnalités
- Améliorer la documentation

## 📞 Support

Si vous rencontrez des problèmes :
1. Vérifiez cette documentation
2. Consultez les logs pour les erreurs
3. Testez avec un seul destinataire d'abord
4. Vérifiez votre configuration SMTP

---

**⚠️ Important :** Respectez les lois anti-spam et les conditions d'utilisation de votre fournisseur d'email. N'envoyez des emails qu'aux personnes qui ont donné leur consentement.
