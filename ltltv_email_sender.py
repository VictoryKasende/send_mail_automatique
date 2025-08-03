#!/usr/bin/env python3
"""
Script d'envoi professionnel personnalisable pour LTL TV
Permet d'envoyer des emails professionnels avec templates et pièces jointes
"""

import csv
import os
import json
from pathlib import Path
from typing import List, Dict, Optional
from send_email import EmailSender, charger_configuration, logger
from datetime import datetime


class LTLTVEmailSender:
    """Gestionnaire d'emails professionnel pour LTL TV"""
    
    def __init__(self, email_sender: EmailSender):
        self.sender = email_sender
        self.base_dir = Path(__file__).parent
        self.images_dir = self.base_dir / "images"
        self.templates_dir = self.base_dir / "templates"
        self.data_dir = self.base_dir / "data"
        
        # Créer les dossiers s'ils n'existent pas
        self.images_dir.mkdir(exist_ok=True)
        self.templates_dir.mkdir(exist_ok=True)
        self.data_dir.mkdir(exist_ok=True)
    
    def charger_destinataires_ltltv(self, fichier_csv: str = None) -> List[Dict]:
        """
        Charge les destinataires depuis le fichier CSV de LTL TV
        
        Args:
            fichier_csv: Nom du fichier CSV (optionnel, prend le premier trouvé)
            
        Returns:
            Liste des destinataires avec leurs informations
        """
        if not fichier_csv:
            # Chercher automatiquement le fichier CSV dans le dossier data
            csv_files = list(self.data_dir.glob("*.csv"))
            if not csv_files:
                logger.error("Aucun fichier CSV trouvé dans le dossier data/")
                return []
            fichier_csv = csv_files[0].name
            logger.info(f"Fichier CSV détecté automatiquement: {fichier_csv}")
        
        chemin_csv = self.data_dir / fichier_csv
        destinataires = []
        
        try:
            with open(chemin_csv, 'r', encoding='utf-8') as fichier:
                lecteur = csv.DictReader(fichier)
                for ligne in lecteur:
                    email = ligne.get('Adresse email', '').strip()
                    nom = ligne.get('Nom complet', '').strip()
                    
                    if email and nom:
                        # Séparer prénom et nom si possible
                        parties_nom = nom.split(' ', 1)
                        prenom = parties_nom[0] if parties_nom else ''
                        nom_famille = parties_nom[1] if len(parties_nom) > 1 else ''
                        
                        destinataires.append({
                            'email': email,
                            'nom_complet': nom,
                            'prenom': prenom,
                            'nom': nom_famille,
                            'ville': ligne.get('Votre ville et pays', ''),
                            'age': ligne.get("Interval d'âge", ''),
                            'genre': ligne.get('Genre', ''),
                            'motivation': ligne.get('Dites-nous quelques mots sur ce qui vous motive à participer à ce programme.', '')
                        })
                        
            logger.info(f"Chargé {len(destinataires)} destinataires depuis {fichier_csv}")
            return destinataires
            
        except Exception as e:
            logger.error(f"Erreur lors du chargement du CSV {chemin_csv}: {str(e)}")
            return []
    
    def obtenir_images_disponibles(self) -> List[str]:
        """Retourne la liste des images disponibles dans le dossier images/"""
        extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
        images = []
        
        for ext in extensions:
            images.extend([f.name for f in self.images_dir.glob(f"*{ext}")])
            images.extend([f.name for f in self.images_dir.glob(f"*{ext.upper()}")])
        
        return sorted(list(set(images)))
    
    def creer_template_html_professionnel(self, titre: str, contenu: str) -> str:
        """
        Crée un template HTML professionnel pour LTL TV
        
        Args:
            titre: Titre principal de l'email
            contenu: Contenu du message
            
        Returns:
            Template HTML formaté
        """
        return f"""
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{titre}</title>
    <style>
        body {{{{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 600px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f9f9f9;
        }}}}
        .container {{{{
            background-color: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}}}
        .header {{{{
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 3px solid #4CAF50;
            padding-bottom: 20px;
        }}}}
        .logo {{{{
            font-size: 28px;
            font-weight: bold;
            color: #4CAF50;
            margin-bottom: 10px;
        }}}}
        .title {{{{
            font-size: 24px;
            color: #2c3e50;
            margin: 20px 0;
        }}}}
        .content {{{{
            font-size: 16px;
            line-height: 1.8;
            margin: 20px 0;
        }}}}
        .highlight {{{{
            background-color: #e8f5e8;
            padding: 15px;
            border-left: 4px solid #4CAF50;
            margin: 20px 0;
            border-radius: 5px;
        }}}}
        .footer {{{{
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #eee;
            text-align: center;
            color: #666;
            font-size: 14px;
        }}}}
        .button {{{{
            display: inline-block;
            background-color: #4CAF50;
            color: white;
            padding: 12px 25px;
            text-decoration: none;
            border-radius: 5px;
            margin: 20px 0;
            font-weight: bold;
        }}}}
        .signature {{{{
            margin-top: 30px;
            font-style: italic;
            color: #555;
        }}}}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="logo">📺 LTL TV</div>
            <h1 class="title">{titre}</h1>
        </div>
        
        <div class="content">
            <p>Bonjour <strong>{{prenom}}</strong>,</p>
            
            {contenu}
            
            <div class="signature">
                <p>Que Dieu vous bénisse abondamment ! 🙏</p>
                <p><strong>L'équipe LTL TV</strong><br>
                <em>"Car la parole de Dieu est vivante et efficace" - Hébreux 4:12</em></p>
            </div>
        </div>
        
        <div class="footer">
            <p>© {datetime.now().year} LTL TV - Tous droits réservés</p>
            <p>Vous recevez cet email car vous vous êtes inscrit(e) à nos programmes.</p>
        </div>
    </div>
</body>
</html>
        """
    
    def envoyer_message_bienvenue_vacances(self) -> Dict:
        """Envoie le message de bienvenue pour le programme 'Mes vacances avec LTL TV'"""
        
        titre = "🌟 Bienvenue dans 'Mes vacances avec LTL TV' !"
        
        contenu = """
            <div class="highlight">
                <h3>🎉 Félicitations pour votre inscription !</h3>
                <p>Nous sommes ravis de vous accueillir dans cette aventure spirituelle exceptionnelle.</p>
            </div>
            
            <p><strong>« Mes vacances avec LTL TV »</strong> est un programme journalier de méditation et d'étude Biblique pour cette fin de vacances, ouvert à tous ceux qui veulent connaître Dieu à travers sa Parole et passer des moments ensemble avec toute l'équipe LTL TV dans une expérience particulière et profonde dans la présence de Dieu.</p>
            
            <h3>🎯 Objectifs du programme :</h3>
            <ul>
                <li>✨ Vous emmener à une connaissance approfondie de la Bible</li>
                <li>🙏 Vivre et mettre en pratique la Parole de Dieu</li>
                <li>👥 Partager des moments enrichissants avec la communauté LTL TV</li>
                <li>📖 Explorer les profondeurs des Écritures tout au long du mois d'août</li>
            </ul>
            
            <div class="highlight">
                <h3>📅 Ce qui vous attend :</h3>
                <p><strong>Durée :</strong> Tout le mois d'août 2025</p>
                <p><strong>Format :</strong> Méditations quotidiennes + Rencontres dominicales Zoom</p>
                <p><strong>Suivi :</strong> Accompagnement personnalisé par notre équipe</p>
            </div>
            
            <p>Préparez-vous à vivre une transformation spirituelle extraordinaire ! Nous croyons que ce temps passé ensemble dans la Parole de Dieu marquera votre vie de façon significative.</p>
            
            <p><strong>Prochaines étapes :</strong></p>
            <ul>
                <li>📱 Vous serez ajouté(e) au groupe WhatsApp du programme</li>
                <li>📧 Vous recevrez les instructions détaillées dans les prochains jours</li>
                <li>📖 Le premier passage biblique vous sera communiqué bientôt</li>
            </ul>
        """
        
        return self.envoyer_email_personnalise(
            titre=titre,
            contenu=contenu,
            sujet="🌟 Bienvenue dans 'Mes vacances avec LTL TV' - Votre aventure spirituelle commence !",
            images_jointes=self.obtenir_images_disponibles()[:1]  # Prendre la première image disponible
        )
    
    def envoyer_email_personnalise(self, 
                                 titre: str, 
                                 contenu: str, 
                                 sujet: str,
                                 images_jointes: List[str] = None,
                                 fichier_csv: str = None) -> Dict:
        """
        Envoie un email personnalisé à tous les destinataires
        
        Args:
            titre: Titre principal de l'email
            contenu: Contenu HTML du message
            sujet: Sujet de l'email
            images_jointes: Liste des noms d'images à joindre
            fichier_csv: Fichier CSV spécifique (optionnel)
            
        Returns:
            Statistiques d'envoi
        """
        # Charger les destinataires
        destinataires = self.charger_destinataires_ltltv(fichier_csv)
        
        if not destinataires:
            return {
                'total': 0,
                'succes': 0,
                'echecs': 0,
                'erreurs': ['Aucun destinataire trouvé']
            }
        
        # Créer le template HTML
        template_html = self.creer_template_html_professionnel(titre, contenu)
        
        # Préparer les pièces jointes
        pieces_jointes = []
        if images_jointes:
            for image in images_jointes:
                chemin_image = self.images_dir / image
                if chemin_image.exists():
                    pieces_jointes.append(str(chemin_image))
                    logger.info(f"Pièce jointe ajoutée: {image}")
                else:
                    logger.warning(f"Image non trouvée: {image}")
        
        # Statistiques
        stats = {
            'total': len(destinataires),
            'succes': 0,
            'echecs': 0,
            'erreurs': []
        }
        
        # Envoi des emails
        for destinataire in destinataires:
            try:
                # Personnaliser le contenu HTML
                html_personnalise = template_html.format(**destinataire)
                
                # Créer une version texte simple
                texte_simple = f"""
Bonjour {destinataire['prenom']},

{titre}

Message de l'équipe LTL TV.

Que Dieu vous bénisse !

L'équipe LTL TV
                """.strip()
                
                # Envoyer l'email
                succes = self.sender.send_email(
                    destinataires=[destinataire['email']],
                    sujet=sujet,
                    corps_text=texte_simple,
                    corps_html=html_personnalise,
                    pieces_jointes=pieces_jointes
                )
                
                if succes:
                    stats['succes'] += 1
                    logger.info(f"Email envoyé à {destinataire['nom_complet']} ({destinataire['email']})")
                else:
                    stats['echecs'] += 1
                    stats['erreurs'].append(f"Échec envoi à {destinataire['email']}")
                    
            except Exception as e:
                stats['echecs'] += 1
                erreur = f"Erreur pour {destinataire.get('email', 'email inconnu')}: {str(e)}"
                stats['erreurs'].append(erreur)
                logger.error(erreur)
        
        return stats


def afficher_menu():
    """Affiche le menu principal"""
    print("\n" + "="*60)
    print("📺 LTL TV - Système d'envoi d'emails professionnel")
    print("="*60)
    print("1. 🌟 Envoyer message de bienvenue 'Mes vacances avec LTL TV'")
    print("2. ✉️  Envoyer un message personnalisé")
    print("3. 📁 Voir les images disponibles")
    print("4. 👥 Voir les destinataires")
    print("5. ❌ Quitter")
    print("="*60)


def envoyer_message_personnalise(ltltv_sender):
    """Interface pour envoyer un message personnalisé"""
    print("\n📝 Création d'un message personnalisé")
    print("-" * 40)
    
    titre = input("Titre principal de l'email: ")
    sujet = input("Sujet de l'email: ")
    
    print("\nContenu du message (format HTML supporté):")
    print("(Tapez 'FIN' sur une ligne vide pour terminer)")
    contenu_lignes = []
    while True:
        ligne = input()
        if ligne.strip() == 'FIN':
            break
        contenu_lignes.append(ligne)
    
    contenu = '\n'.join(contenu_lignes)
    
    # Afficher les images disponibles
    images = ltltv_sender.obtenir_images_disponibles()
    if images:
        print(f"\n📸 Images disponibles: {', '.join(images)}")
        images_selectionnees = input("Images à joindre (séparées par des virgules, ou vide): ").strip()
        if images_selectionnees:
            images_jointes = [img.strip() for img in images_selectionnees.split(',')]
        else:
            images_jointes = []
    else:
        print("\n⚠️  Aucune image trouvée dans le dossier images/")
        images_jointes = []
    
    # Confirmation
    print(f"\n📧 Prêt à envoyer:")
    print(f"   Titre: {titre}")
    print(f"   Sujet: {sujet}")
    print(f"   Images: {images_jointes if images_jointes else 'Aucune'}")
    
    confirmation = input("\nConfirmer l'envoi? (oui/non): ").lower()
    
    if confirmation in ['oui', 'o', 'yes', 'y']:
        return ltltv_sender.envoyer_email_personnalise(
            titre=titre,
            contenu=contenu,
            sujet=sujet,
            images_jointes=images_jointes
        )
    else:
        print("❌ Envoi annulé")
        return None


def main():
    """Fonction principale avec menu interactif"""
    try:
        # Chargement de la configuration
        config = charger_configuration()
        
        # Création des instances
        sender = EmailSender(
            smtp_server=config['smtp_server'],
            port=config['port'],
            email=config['email'],
            password=config['password']
        )
        
        ltltv_sender = LTLTVEmailSender(sender)
        
        while True:
            afficher_menu()
            choix = input("Votre choix (1-5): ").strip()
            
            if choix == '1':
                print("\n🌟 Envoi du message de bienvenue...")
                stats = ltltv_sender.envoyer_message_bienvenue_vacances()
                
            elif choix == '2':
                stats = envoyer_message_personnalise(ltltv_sender)
                
            elif choix == '3':
                images = ltltv_sender.obtenir_images_disponibles()
                print(f"\n📸 Images disponibles dans le dossier images/:")
                if images:
                    for i, image in enumerate(images, 1):
                        print(f"   {i}. {image}")
                else:
                    print("   Aucune image trouvée")
                print(f"\n💡 Ajoutez vos images dans: {ltltv_sender.images_dir}")
                continue
                
            elif choix == '4':
                destinataires = ltltv_sender.charger_destinataires_ltltv()
                print(f"\n👥 Destinataires trouvés: {len(destinataires)}")
                for i, dest in enumerate(destinataires[:5], 1):  # Afficher les 5 premiers
                    print(f"   {i}. {dest['nom_complet']} - {dest['email']}")
                if len(destinataires) > 5:
                    print(f"   ... et {len(destinataires) - 5} autres")
                continue
                
            elif choix == '5':
                print("\n👋 Au revoir ! Que Dieu vous bénisse !")
                break
                
            else:
                print("❌ Choix invalide, veuillez réessayer")
                continue
            
            # Afficher les résultats si stats est défini
            if 'stats' in locals() and stats:
                print(f"\n📊 Résultats de l'envoi:")
                print(f"   Total: {stats['total']}")
                print(f"   ✅ Succès: {stats['succes']}")
                print(f"   ❌ Échecs: {stats['echecs']}")
                
                if stats['erreurs']:
                    print("\n🔴 Erreurs rencontrées:")
                    for erreur in stats['erreurs'][:3]:  # Afficher les 3 premières erreurs
                        print(f"   - {erreur}")
                    if len(stats['erreurs']) > 3:
                        print(f"   ... et {len(stats['erreurs']) - 3} autres erreurs")
            
            input("\nAppuyez sur Entrée pour continuer...")
            
    except Exception as e:
        logger.error(f"Erreur dans la fonction principale: {str(e)}")
        print(f"❌ Erreur: {str(e)}")


if __name__ == "__main__":
    main()
