# Instructions Copilot pour le Projet d'Envoi Automatique d'Emails

<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

## Description du Projet
Ce projet est un script Python pour l'envoi automatique d'emails. Il utilise la bibliothèque `smtplib` pour envoyer des emails et peut être configuré pour différents fournisseurs de messagerie.

## Instructions Spécifiques
- Utiliser des bonnes pratiques de sécurité pour la gestion des mots de passe et credentials
- Implémenter la gestion d'erreurs appropriée pour les connexions SMTP
- Utiliser des variables d'environnement pour les informations sensibles
- Supporter différents formats d'emails (texte et HTML)
- Inclure des logs appropriés pour le suivi des envois

## Bibliothèques Recommandées
- `smtplib` pour l'envoi d'emails
- `email` pour la construction des messages
- `python-dotenv` pour la gestion des variables d'environnement
- `logging` pour les logs
