# 🚀 Guide de Démarrage Rapide - LTL TV Email Sender

## 📧 Envoi du Message de Bienvenue "Mes vacances avec LTL TV"

### 1. Préparation
```bash
# Vérifiez que vos destinataires sont dans le dossier data/
ls data/*.csv

# Ajoutez vos images dans le dossier images/
cp /chemin/vers/vos/images/* images/
```

### 2. Lancement
```bash
python ltltv_email_sender.py
```

### 3. Menu
- **Option 1** : Envoie automatiquement le message de bienvenue pré-configuré
- **Option 2** : Créer un message personnalisé
- **Option 3** : Voir les images disponibles
- **Option 4** : Voir la liste des destinataires

## 🎨 Personnalisation

### Messages personnalisés
1. Lancez le script : `python ltltv_email_sender.py`
2. Choisissez l'option 2
3. Remplissez :
   - Titre principal
   - Sujet de l'email
   - Contenu (HTML supporté)
   - Images à joindre

### Templates avancés
```bash
python configurator.py
```

## 📁 Structure recommandée

```
send_mail_automatique/
├── data/
│   └── Mes vacances avec LTL TV.csv  # Vos destinataires
├── images/
│   ├── logo_ltltv.png                # Logo LTL TV
│   ├── banniere_vacances.jpg         # Bannière du programme
│   └── photo_equipe.jpg              # Photo de l'équipe
├── templates/
│   ├── bienvenue_vacances_ltltv.html # Template de bienvenue
│   ├── newsletter_standard.html      # Template newsletter
│   ├── invitation_evenement.html     # Template invitation
│   ├── remerciement.html            # Template remerciement
│   └── README_TEMPLATES.md          # Guide des templates
├── ltltv_email_sender.py             # Script principal
└── configurator.py                   # Configurateur avancé
```

## 📧 Templates disponibles

Le dossier `templates/` contient des modèles d'emails prêts à l'emploi :

### 🙏 **bienvenue_vacances_ltltv.html**
- Message de bienvenue pour "Mes vacances avec LTL TV"
- Design spirituel avec versets bibliques
- Variables : `{nom_complet}`, `{prenom}`, `{email}`

### 📰 **newsletter_standard.html**
- Template pour newsletters et communications générales
- Design professionnel et épuré
- Variables : `{nom_complet}`, `{titre_principal}`, `{contenu_principal}`

### 🎉 **invitation_evenement.html**
- Template pour invitations à des événements
- Design festif avec call-to-action
- Variables : `{nom_evenement}`, `{date_evenement}`, `{lieu_evenement}`, etc.

### ❤️ **remerciement.html**
- Template pour messages de remerciement
- Design chaleureux et reconnaissant
- Variables : `{message_remerciement}`, `{raison_remerciement}`

## 🔧 Variables disponibles dans les templates

Dans vos messages, vous pouvez utiliser :
- `{prenom}` - Prénom du destinataire
- `{nom_complet}` - Nom complet
- `{email}` - Adresse email
- `{ville}` - Ville et pays
- `{genre}` - Genre
- `{motivation}` - Motivation pour participer

## ⚡ Utilisation rapide

```bash
# Envoi direct du message de bienvenue
python ltltv_email_sender.py
# Puis tapez "1" et "oui"
```

## 🎯 Messages types

### Message de bienvenue (déjà configuré)
- Utilise un design professionnel
- Inclut toutes les informations du programme
- Personnalisé pour chaque destinataire

### Messages personnalisés
- Design adaptable
- Support HTML complet
- Pièces jointes automatiques
- Personnalisation avancée

## 📞 Support

Si vous avez des questions :
1. Vérifiez le fichier README.md principal
2. Consultez les logs dans `email_log.log`
3. Testez avec un seul destinataire d'abord
4. **Consultez `templates/README_TEMPLATES.md` pour les templates**

## 🎨 Personnaliser les templates

Pour modifier un template existant :
1. Ouvrez le fichier dans `templates/`
2. Modifiez le HTML selon vos besoins
3. Gardez les variables entre `{}`
4. Testez avec le script de votre choix

Pour créer un nouveau template :
1. Copiez un template existant
2. Renommez-le
3. Personnalisez le contenu et le style
4. Ajoutez-le à votre script d'envoi
