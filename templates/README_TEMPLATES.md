# 📧 Guide des Templates Email LTL TV

## 📁 Structure du dossier templates/

```
templates/
├── bienvenue_vacances_ltltv.html      # Message de bienvenue "Mes vacances avec LTL TV"
├── bienvenue_vacances_ltltv.txt       # Version texte du message de bienvenue
├── newsletter_standard.html           # Template de newsletter générique
├── newsletter_standard.txt            # Version texte de la newsletter
├── invitation_evenement.html          # Template d'invitation à un événement
├── remerciement.html                  # Template de remerciement
└── README_TEMPLATES.md               # Ce fichier
```

## 🎨 Templates disponibles

### 1. 🙏 Bienvenue "Mes vacances avec LTL TV"
**Fichiers :** `bienvenue_vacances_ltltv.html` + `.txt`

**Utilisation :** Message de bienvenue pour le programme spirituel

**Variables disponibles :**
- `{nom_complet}` - Nom complet du destinataire
- `{prenom}` - Prénom (si disponible dans le CSV)
- `{email}` - Adresse email

**Style :** Design spirituel avec versets bibliques, couleurs apaisantes

---

### 2. 📰 Newsletter Standard
**Fichiers :** `newsletter_standard.html` + `.txt`

**Utilisation :** Communications générales, annonces, nouvelles

**Variables disponibles :**
- `{nom_complet}` - Nom complet du destinataire
- `{titre_principal}` - Titre de la newsletter
- `{contenu_principal}` - Contenu principal (HTML supporté)

**Style :** Design professionnel, épuré, adaptable

---

### 3. 🎉 Invitation Événement
**Fichiers :** `invitation_evenement.html`

**Utilisation :** Invitations à des événements, conférences, réunions

**Variables disponibles :**
- `{nom_complet}` - Nom complet
- `{nom_evenement}` - Nom de l'événement
- `{date_evenement}` - Date de l'événement
- `{heure_evenement}` - Heure de l'événement
- `{lieu_evenement}` - Lieu de l'événement
- `{description_evenement}` - Description de l'événement
- `{raisons_participation}` - Pourquoi participer
- `{lien_inscription}` - Lien pour s'inscrire

**Style :** Design festif avec dégradés colorés, call-to-action visible

---

### 4. ❤️ Remerciement
**Fichiers :** `remerciement.html`

**Utilisation :** Messages de remerciement pour dons, participation, soutien

**Variables disponibles :**
- `{nom_complet}` - Nom complet
- `{message_remerciement}` - Message principal de remerciement
- `{raison_remerciement}` - Raison du remerciement (don, participation, etc.)

**Style :** Design chaleureux avec couleurs douces, ton reconnaissant

## 🛠️ Comment utiliser les templates

### 1. Avec le script principal
```bash
python ltltv_email_sender.py
```
Choisissez l'option correspondante dans le menu.

### 2. Avec le configurateur
```bash
python configurator.py
```
Sélectionnez un template et personnalisez les variables.

### 3. Programmation directe
```python
from send_email import EmailSender
from jinja2 import Template

# Charger un template
with open('templates/newsletter_standard.html', 'r', encoding='utf-8') as f:
    template_content = f.read()

# Remplacer les variables
template = Template(template_content)
message_html = template.render(
    nom_complet="Jean Dupont",
    titre_principal="Nouvelles de LTL TV",
    contenu_principal="<h2>Actualités importantes...</h2>"
)
```

## ✨ Créer un nouveau template

### 1. Créer le fichier HTML
```html
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Mon Template</title>
    <style>
        /* Vos styles CSS */
    </style>
</head>
<body>
    <div class="container">
        <h1>{titre_principal}</h1>
        <p>Bonjour {nom_complet},</p>
        
        {contenu_variable}
        
        <div class="footer">
            L'équipe LTL TV
        </div>
    </div>
</body>
</html>
```

### 2. Variables recommandées
- `{nom_complet}` - Toujours inclure
- `{prenom}` - Si disponible
- `{email}` - Pour personnalisation
- Variables spécifiques selon le contexte

### 3. Styles recommandés
- **Largeur max :** 600-650px
- **Polices :** Web-safe (Arial, Georgia, Verdana)
- **Couleurs :** Cohérentes avec la marque LTL TV
- **Responsive :** Compatible mobile

## 🎨 Guide de style LTL TV

### Couleurs principales
- **Rouge LTL :** #e74c3c
- **Bleu spirituel :** #3498db, #2980b9
- **Vert espoir :** #27ae60, #2ecc71
- **Gris texte :** #2c3e50, #34495e

### Polices
- **Titres :** Georgia, serif (spirituel)
- **Corps :** Arial, sans-serif (lisible)
- **Accents :** Verdana, sans-serif (moderne)

### Éléments récurrents
- Logo LTL TV en en-tête
- Versets bibliques en citation
- Footer avec coordonnées
- Call-to-action visible

## 📱 Test et validation

### 1. Test visuel
- Ouvrir le fichier HTML dans un navigateur
- Vérifier sur mobile (responsive)
- Tester avec différentes longueurs de contenu

### 2. Test des variables
```python
# Test rapide des variables
template_test = """
<h1>{titre_test}</h1>
<p>Bonjour {nom_test}</p>
"""

from jinja2 import Template
template = Template(template_test)
result = template.render(titre_test="Test", nom_test="Jean")
print(result)
```

### 3. Test d'envoi
- Toujours tester avec un seul destinataire d'abord
- Vérifier les pièces jointes
- Contrôler l'affichage dans différents clients email

## 🔄 Maintenance des templates

### Mise à jour régulière
- Vérifier les liens
- Mettre à jour les informations de contact
- Adapter le style si nécessaire

### Sauvegarde
- Garder des copies des templates fonctionnels
- Versionner les modifications importantes
- Documenter les changements

---

**💡 Conseil :** Commencez toujours par tester vos templates avec des données fictives avant l'envoi en masse !
