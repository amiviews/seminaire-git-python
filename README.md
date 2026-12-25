# Séminaire Git et GitHub pour développeurs Python

Dépôt du séminaire du **dimanche 27 décembre 2026**, de 9 h à 15 h 30, à **UNITECH**.

Ce dépôt sert aux exercices de la journée : vous allez le copier (fork), y ajouter votre fichier et proposer votre modification avec une **pull request**.

## Contenu du dépôt

| Fichier ou dossier | À quoi il sert |
| --- | --- |
| `README.md` | Cette page : présentation du dépôt et consignes |
| `bonjour.py` | Premier script Python, pour tester `git clone` et `python` |
| `accueil.py` | Fichier utilisé pour l'exercice de conflit (module 5) |
| `equipes/` | Dossier où chaque participant ajoute un fichier à son nom (module 4) |

## Avant de commencer

1. Avoir un compte sur [github.com](https://github.com) avec l'adresse e-mail validée.
2. Avoir installé **Termux** (Android) ou **a-Shell** (iPhone), ou utiliser GitHub Codespaces.
3. Avoir configuré Git avec votre nom et votre e-mail :

```bash
git config --global user.name "Prénom Nom"
git config --global user.email "vous@exemple.com"
```

4. Avoir créé un jeton d'accès (Personal Access Token), qui remplace le mot de passe dans le terminal.

Tout est expliqué dans la section 2 du **guide de l'étudiant**.

## Exercice : ajouter votre nom au dépôt

1. Touchez **Fork** en haut de cette page pour copier le dépôt sur votre compte.
2. Dans votre copie, ouvrez le dossier `equipes/`.
3. Touchez **Add file › Create new file** et nommez le fichier `<votre-nom>.md`, par exemple `marie-joseph.md`.
4. Écrivez votre nom, votre filière et une phrase sur ce que vous aimeriez coder.
5. Touchez **Commit changes**.
6. Touchez **Contribute › Open pull request**, décrivez votre ajout, puis **Create pull request**.

Le formateur relit votre pull request, la commente si besoin et la fusionne.

## Tester en ligne de commande

```bash
git clone https://github.com/<votre-nom>/seminaire-git-python.git
cd seminaire-git-python
python bonjour.py
```

Sur iPhone avec a-Shell, remplacez `git` par `lg2`.

## Règles du dépôt

- Ne modifiez que votre propre fichier dans `equipes/`.
- Un fichier par personne, nommé en minuscules, sans espaces ni accents.
- Ne publiez jamais de mot de passe ni de jeton dans un fichier.

## Contact

- Inscription et questions : **3626-9778**
- Groupe WhatsApp du séminaire : https://chat.whatsapp.com/H7du2XhoBTj8a12LjzlN2o
