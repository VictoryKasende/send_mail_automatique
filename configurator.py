#!/usr/bin/env python3
"""
Script de configuration rapide pour créer des messages personnalisés
Permet de créer facilement des templates et de gérer les images
"""

import json
import os
from pathlib import Path
from datetime import datetime


class ConfiguratorLTLTV:
    """Configurateur pour faciliter la création de messages"""
    
    def __init__(self):
        self.base_dir = Path(__file__).parent
        self.templates_dir = self.base_dir / "templates"
        self.images_dir = self.base_dir / "images"
        self.configs_dir = self.base_dir / "message_configs"
        
        # Créer les dossiers
        self.templates_dir.mkdir(exist_ok=True)
        self.images_dir.mkdir(exist_ok=True)
        self.configs_dir.mkdir(exist_ok=True)
    
    def creer_template_message(self, nom_template: str):
        """Crée un nouveau template de message"""
        print(f"\n📝 Création du template: {nom_template}")
        print("-" * 50)
        
        titre = input("Titre principal: ")
        sujet = input("Sujet de l'email: ")
        
        print("\nContenu du message:")
        print("(Vous pouvez utiliser du HTML. Tapez 'FIN' pour terminer)")
        
        contenu_lignes = []
        while True:
            ligne = input()
            if ligne.strip() == 'FIN':
                break
            contenu_lignes.append(ligne)
        
        contenu = '\n'.join(contenu_lignes)
        
        # Sauvegarder le template
        template_data = {
            'nom': nom_template,
            'titre': titre,
            'sujet': sujet,
            'contenu': contenu,
            'date_creation': str(datetime.now()),
            'images_recommandees': []
        }
        
        fichier_template = self.configs_dir / f"{nom_template.replace(' ', '_').lower()}.json"
        
        with open(fichier_template, 'w', encoding='utf-8') as f:
            json.dump(template_data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Template sauvegardé: {fichier_template}")
        return template_data
    
    def lister_templates(self):
        """Liste tous les templates disponibles"""
        templates = list(self.configs_dir.glob("*.json"))
        
        if not templates:
            print("\n📝 Aucun template trouvé")
            return []
        
        print(f"\n📝 Templates disponibles ({len(templates)}):")
        for i, template_file in enumerate(templates, 1):
            try:
                with open(template_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                print(f"   {i}. {data.get('nom', template_file.stem)}")
            except:
                print(f"   {i}. {template_file.stem} (erreur de lecture)")
        
        return templates
    
    def charger_template(self, nom_ou_index):
        """Charge un template existant"""
        templates = list(self.configs_dir.glob("*.json"))
        
        if not templates:
            return None
        
        # Si c'est un index
        try:
            index = int(nom_ou_index) - 1
            if 0 <= index < len(templates):
                template_file = templates[index]
            else:
                return None
        except:
            # Si c'est un nom
            template_file = self.configs_dir / f"{nom_ou_index.replace(' ', '_').lower()}.json"
            if not template_file.exists():
                return None
        
        try:
            with open(template_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return None
    
    def guide_images(self):
        """Guide pour ajouter des images"""
        print(f"\n📸 Guide pour ajouter des images")
        print("-" * 40)
        print(f"Dossier des images: {self.images_dir}")
        print("\n📋 Instructions:")
        print("1. Copiez vos images dans le dossier 'images/'")
        print("2. Formats supportés: .jpg, .jpeg, .png, .gif, .bmp")
        print("3. Noms recommandés:")
        print("   - logo_ltltv.png")
        print("   - banniere_vacances.jpg")
        print("   - image_meditation.png")
        print("   - photo_equipe.jpg")
        
        # Lister les images existantes
        images = []
        for ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp']:
            images.extend(self.images_dir.glob(f"*{ext}"))
            images.extend(self.images_dir.glob(f"*{ext.upper()}"))
        
        if images:
            print(f"\n✅ Images déjà présentes ({len(images)}):")
            for img in images:
                print(f"   - {img.name}")
        else:
            print("\n⚠️  Aucune image trouvée")
        
        return images


def main():
    """Menu principal du configurateur"""
    from datetime import datetime
    
    config = ConfiguratorLTLTV()
    
    while True:
        print("\n" + "="*50)
        print("🔧 Configurateur LTL TV Email")
        print("="*50)
        print("1. 📝 Créer un nouveau template")
        print("2. 📋 Voir les templates existants")
        print("3. 🔄 Utiliser un template existant")
        print("4. 📸 Guide des images")
        print("5. ❌ Retour")
        print("="*50)
        
        choix = input("Votre choix (1-5): ").strip()
        
        if choix == '1':
            nom = input("\nNom du template: ")
            config.creer_template_message(nom)
            
        elif choix == '2':
            config.lister_templates()
            
        elif choix == '3':
            templates = config.lister_templates()
            if templates:
                selection = input("\nNuméro du template à charger: ")
                template = config.charger_template(selection)
                if template:
                    print(f"\n📝 Template: {template['nom']}")
                    print(f"📧 Sujet: {template['sujet']}")
                    print(f"📄 Contenu: {template['contenu'][:100]}...")
                    
                    utiliser = input("\nUtiliser ce template? (oui/non): ").lower()
                    if utiliser in ['oui', 'o', 'yes', 'y']:
                        print("💡 Lancez 'python ltltv_email_sender.py' et choisissez l'option 2")
                        print("   puis copiez-collez le contenu du template")
                else:
                    print("❌ Template non trouvé")
            
        elif choix == '4':
            config.guide_images()
            
        elif choix == '5':
            break
            
        else:
            print("❌ Choix invalide")
        
        if choix != '5':
            input("\nAppuyez sur Entrée pour continuer...")


if __name__ == "__main__":
    main()
