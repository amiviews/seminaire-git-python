"""
bonjour.py - Premier script du séminaire Git et GitHub
UNITECH, dimanche 27 décembre 2026

But : vérifier que Python fonctionne sur votre appareil après un git clone.

Pour l'exécuter :
    python bonjour.py

Exercice (module 3) :
    1. Modifiez la ligne marquée « À MODIFIER » avec votre prénom.
    2. Exécutez le script pour vérifier.
    3. Enregistrez votre modification avec Git :
         git add bonjour.py
         git commit -m "Ajouter mon prénom"
         git push
"""

import platform
from datetime import date

# À MODIFIER : remplacez "Développeur" par votre prénom
prenom = "Développeur"

print("=" * 40)
print(f"Bonjour {prenom} !")
print("Bienvenue au séminaire Git et GitHub à UNITECH.")
print("=" * 40)
print(f"Date du jour     : {date.today().strftime('%d/%m/%Y')}")
print(f"Version de Python : {platform.python_version()}")
print()
print("Si vous lisez ce message, Python fonctionne sur votre appareil.")
print("Prochaine étape : modifier ce fichier et faire votre premier commit !")
