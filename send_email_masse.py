#!/usr/bin/env python3
"""
Script d'envoi d'emails en masse avec template
Permet d'envoyer des emails personnalisés à partir d'un fichier CSV
"""

import csv
import os
from typing import Dict, List
from pathlib import Path
from send_email import EmailSender, charger_configuration, logger

try:
    from jinja2 import Template
    JINJA_DISPONIBLE = True
except ImportError:
    JINJA_DISPONIBLE = False
    logger.warning("Jinja2 non installé. Templates avancés non disponibles.")


class EmailMasseSender:
    """Gestionnaire pour l'envoi d'emails en masse"""
    
    def __init__(self, email_sender: EmailSender):
        self.sender = email_sender
    
    def charger_destinataires_csv(self, chemin_csv: str) -> List[Dict]:
        """
        Charge la liste des destinataires depuis un fichier CSV
        
        Format attendu du CSV:
        email,nom,prenom,autre_champ
        john@example.com,Doe,John,info_supplementaire
        
        Args:
            chemin_csv: Chemin vers le fichier CSV
            
        Returns:
            Liste de dictionnaires contenant les informations des destinataires
        """
        destinataires = []
        
        try:
            with open(chemin_csv, 'r', encoding='utf-8') as fichier:
                lecteur = csv.DictReader(fichier)
                for ligne in lecteur:
                    if ligne.get('email'):  # Vérifie qu'il y a une adresse email
                        destinataires.append(ligne)
                        
            logger.info(f"Chargé {len(destinataires)} destinataires depuis {chemin_csv}")
            return destinataires
            
        except Exception as e:
            logger.error(f"Erreur lors du chargement du CSV {chemin_csv}: {str(e)}")
            return []
    
    def generer_message_personnalise(self, template: str, donnees: Dict) -> str:
        """
        Génère un message personnalisé en remplaçant les variables
        
        Args:
            template: Template du message avec des variables {nom}, {prenom}, etc.
            donnees: Dictionnaire avec les données du destinataire
            
        Returns:
            Message personnalisé
        """
        try:
            if JINJA_DISPONIBLE:
                # Utilisation de Jinja2 pour des templates avancés
                template_jinja = Template(template)
                return template_jinja.render(**donnees)
            else:
                # Remplacement simple avec format()
                return template.format(**donnees)
                
        except Exception as e:
            logger.error(f"Erreur lors de la génération du message: {str(e)}")
            return template  # Retourne le template original en cas d'erreur
    
    def envoyer_emails_masse(self, 
                            destinataires: List[Dict], 
                            sujet_template: str,
                            corps_template: str,
                            corps_html_template: str = None) -> Dict:
        """
        Envoie des emails personnalisés à une liste de destinataires
        
        Args:
            destinataires: Liste des destinataires avec leurs données
            sujet_template: Template du sujet avec variables
            corps_template: Template du corps en texte avec variables
            corps_html_template: Template du corps HTML avec variables (optionnel)
            
        Returns:
            Dictionnaire avec les statistiques d'envoi
        """
        stats = {
            'total': len(destinataires),
            'succes': 0,
            'echecs': 0,
            'erreurs': []
        }
        
        for destinataire in destinataires:
            try:
                # Génération du contenu personnalisé
                sujet = self.generer_message_personnalise(sujet_template, destinataire)
                corps_text = self.generer_message_personnalise(corps_template, destinataire)
                
                corps_html = None
                if corps_html_template:
                    corps_html = self.generer_message_personnalise(corps_html_template, destinataire)
                
                # Envoi de l'email
                succes = self.sender.send_email(
                    destinataires=[destinataire['email']],
                    sujet=sujet,
                    corps_text=corps_text,
                    corps_html=corps_html
                )
                
                if succes:
                    stats['succes'] += 1
                    logger.info(f"Email envoyé à {destinataire['email']}")
                else:
                    stats['echecs'] += 1
                    stats['erreurs'].append(f"Échec envoi à {destinataire['email']}")
                    
            except Exception as e:
                stats['echecs'] += 1
                erreur = f"Erreur pour {destinataire.get('email', 'email inconnu')}: {str(e)}"
                stats['erreurs'].append(erreur)
                logger.error(erreur)
        
        return stats


def creer_exemple_csv():
    """Crée un fichier CSV d'exemple pour les tests"""
    chemin_csv = "exemple_destinataires.csv"
    
    if not os.path.exists(chemin_csv):
        with open(chemin_csv, 'w', newline='', encoding='utf-8') as fichier:
            writer = csv.writer(fichier)
            writer.writerow(['email', 'nom', 'prenom', 'entreprise'])
            writer.writerow(['john.doe@example.com', 'Doe', 'John', 'Entreprise A'])
            writer.writerow(['jane.smith@example.com', 'Smith', 'Jane', 'Entreprise B'])
            writer.writerow(['bob.wilson@example.com', 'Wilson', 'Bob', 'Entreprise C'])
        
        print(f"✅ Fichier d'exemple créé: {chemin_csv}")
        print("⚠️  Modifiez les adresses email avant d'utiliser ce fichier!")
    else:
        print(f"📄 Le fichier {chemin_csv} existe déjà")


def main():
    """Fonction principale pour l'envoi en masse"""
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
        
        masse_sender = EmailMasseSender(sender)
        
        # Création du fichier CSV d'exemple
        creer_exemple_csv()
        
        # Chargement des destinataires (remplacez par votre fichier)
        destinataires = masse_sender.charger_destinataires_csv("exemple_destinataires.csv")
        
        if not destinataires:
            print("❌ Aucun destinataire trouvé")
            return
        
        # Templates pour l'email
        sujet_template = "Bonjour {prenom} - Information importante"
        
        corps_template = """
Bonjour {prenom} {nom},

J'espère que vous allez bien.

Je vous contacte concernant {entreprise}.

Cordialement,
L'équipe d'envoi automatique
        """
        
        corps_html_template = """
<html>
<body>
    <h2>Bonjour {prenom} {nom},</h2>
    
    <p>J'espère que vous allez bien.</p>
    
    <p>Je vous contacte concernant <strong>{entreprise}</strong>.</p>
    
    <p>Cordialement,<br>
    <em>L'équipe d'envoi automatique</em></p>
</body>
</html>
        """
        
        # Demande de confirmation
        print(f"📧 Prêt à envoyer des emails à {len(destinataires)} destinataires")
        print("⚠️  ATTENTION: Vérifiez vos templates et destinataires avant de continuer!")
        
        confirmation = input("Voulez-vous continuer? (oui/non): ").lower()
        
        if confirmation in ['oui', 'o', 'yes', 'y']:
            # Envoi des emails
            print("📤 Envoi en cours...")
            stats = masse_sender.envoyer_emails_masse(
                destinataires=destinataires,
                sujet_template=sujet_template,
                corps_template=corps_template,
                corps_html_template=corps_html_template
            )
            
            # Affichage des résultats
            print(f"\n📊 Résultats de l'envoi:")
            print(f"   Total: {stats['total']}")
            print(f"   ✅ Succès: {stats['succes']}")
            print(f"   ❌ Échecs: {stats['echecs']}")
            
            if stats['erreurs']:
                print("\n🔴 Erreurs rencontrées:")
                for erreur in stats['erreurs']:
                    print(f"   - {erreur}")
        else:
            print("❌ Envoi annulé")
            
    except Exception as e:
        logger.error(f"Erreur dans la fonction principale: {str(e)}")
        print(f"❌ Erreur: {str(e)}")


if __name__ == "__main__":
    main()
