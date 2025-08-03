#!/usr/bin/env python3
"""
Script d'envoi automatique d'emails
Auteur: Victory
Date: Août 2025
"""

import smtplib
import ssl
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from typing import List, Optional
import os
from pathlib import Path

# Configuration du logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('email_log.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class EmailSender:
    """Classe pour gérer l'envoi automatique d'emails"""
    
    def __init__(self, smtp_server: str, port: int, email: str, password: str):
        """
        Initialise le gestionnaire d'emails
        
        Args:
            smtp_server: Serveur SMTP (ex: smtp.gmail.com)
            port: Port SMTP (587 pour TLS, 465 pour SSL)
            email: Adresse email de l'expéditeur
            password: Mot de passe ou mot de passe d'application
        """
        self.smtp_server = smtp_server
        self.port = port
        self.email = email
        self.password = password
        
    def send_email(self, 
                   destinataires: List[str], 
                   sujet: str, 
                   corps_text: str, 
                   corps_html: Optional[str] = None,
                   pieces_jointes: Optional[List[str]] = None) -> bool:
        """
        Envoie un email aux destinataires spécifiés
        
        Args:
            destinataires: Liste des adresses email des destinataires
            sujet: Sujet de l'email
            corps_text: Corps du message en texte brut
            corps_html: Corps du message en HTML (optionnel)
            pieces_jointes: Liste des chemins vers les fichiers à joindre
            
        Returns:
            bool: True si l'envoi a réussi, False sinon
        """
        try:
            # Création du message
            message = MIMEMultipart("alternative")
            message["From"] = self.email
            message["To"] = ", ".join(destinataires)
            message["Subject"] = sujet
            
            # Ajout du corps en texte brut
            partie_text = MIMEText(corps_text, "plain", "utf-8")
            message.attach(partie_text)
            
            # Ajout du corps en HTML si fourni
            if corps_html:
                partie_html = MIMEText(corps_html, "html", "utf-8")
                message.attach(partie_html)
            
            # Ajout des pièces jointes si fournies
            if pieces_jointes:
                for fichier in pieces_jointes:
                    self._ajouter_piece_jointe(message, fichier)
            
            # Envoi de l'email
            context = ssl.create_default_context()
            
            with smtplib.SMTP(self.smtp_server, self.port) as server:
                server.starttls(context=context)
                server.login(self.email, self.password)
                text = message.as_string()
                server.sendmail(self.email, destinataires, text)
            
            logger.info(f"Email envoyé avec succès à {len(destinataires)} destinataire(s)")
            return True
            
        except Exception as e:
            logger.error(f"Erreur lors de l'envoi de l'email: {str(e)}")
            return False
    
    def _ajouter_piece_jointe(self, message: MIMEMultipart, chemin_fichier: str):
        """Ajoute une pièce jointe au message"""
        try:
            with open(chemin_fichier, "rb") as fichier:
                partie = MIMEBase('application', 'octet-stream')
                partie.set_payload(fichier.read())
            
            encoders.encode_base64(partie)
            nom_fichier = Path(chemin_fichier).name
            partie.add_header(
                'Content-Disposition',
                f'attachment; filename= {nom_fichier}'
            )
            message.attach(partie)
            logger.info(f"Pièce jointe ajoutée: {nom_fichier}")
            
        except Exception as e:
            logger.error(f"Erreur lors de l'ajout de la pièce jointe {chemin_fichier}: {str(e)}")


def charger_configuration():
    """Charge la configuration depuis les variables d'environnement"""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        logger.warning("python-dotenv non installé. Utilisation des variables d'environnement système.")
    
    config = {
        'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
        'port': int(os.getenv('SMTP_PORT', '587')),
        'email': os.getenv('EMAIL_ADDRESS'),
        'password': os.getenv('EMAIL_PASSWORD')
    }
    
    if not config['email'] or not config['password']:
        raise ValueError("EMAIL_ADDRESS et EMAIL_PASSWORD doivent être définis")
    
    return config


def main():
    """Fonction principale - exemple d'utilisation"""
    try:
        # Chargement de la configuration
        config = charger_configuration()
        
        # Création de l'instance EmailSender
        sender = EmailSender(
            smtp_server=config['smtp_server'],
            port=config['port'],
            email=config['email'],
            password=config['password']
        )
        
        # Exemple d'envoi d'email
        destinataires = ["victorykasende@gmail.com"]  # Remplacez par les vrais destinataires
        sujet = "Test d'envoi automatique"
        
        corps_text = """
        Bonjour,
        
        Ceci est un test d'envoi automatique d'email.
        
        Cordialement,
        Script d'envoi automatique
        """
        
        corps_html = """
        <html>
          <body>
            <h2>Bonjour,</h2>
            <p>Ceci est un <b>test d'envoi automatique</b> d'email.</p>
            <p>Cordialement,<br>
               <i>Script d'envoi automatique</i>
            </p>
          </body>
        </html>
        """
        
        # Envoi de l'email
        succes = sender.send_email(
            destinataires=destinataires,
            sujet=sujet,
            corps_text=corps_text,
            corps_html=corps_html
        )
        
        if succes:
            print("✅ Email envoyé avec succès!")
        else:
            print("❌ Échec de l'envoi de l'email")
            
    except Exception as e:
        logger.error(f"Erreur dans la fonction principale: {str(e)}")
        print(f"❌ Erreur: {str(e)}")


if __name__ == "__main__":
    main()
