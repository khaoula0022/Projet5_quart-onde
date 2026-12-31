# Publier le Projet 5 sur GitHub — pas à pas

Le projet est **complet et prêt** : il tient en **3 fichiers** à la racine du dépôt.

| Fichier | Rôle |
|---|---|
| `index.html` | L'application (le « code » du simulateur, fichier unique, aucune installation) |
| `RAPPORT.md` | Le rapport technique |
| `README.md` | La page de présentation du dépôt GitHub |

Tu as deux méthodes : **A) par le site GitHub (recommandée, sans terminal)** ou **B) par les commandes Git**.

---

## Méthode A — Upload sur le site GitHub (la plus simple)

### 1. Créer le dépôt vide
1. Va sur **https://github.com/new** (connecté à ton compte).
2. **Repository name** : `projet5-quart-onde`
3. **Public**, description facultative : `Adaptation par transformateur quart d'onde — GSR`
4. ⚠️ **Ne coche RIEN** : ni « Add a README file », ni « Add .gitignore », ni licence. Le dépôt doit être **vide**.
5. Clique sur **Create repository**.

### 2. Envoyer les 3 fichiers
1. Sur la page du dépôt, clique sur **Add file ▸ Upload files**.
2. Glisse-dépose les 3 fichiers (`index.html`, `RAPPORT.md`, `README.md`) — ou clique pour les choisir sur ton ordinateur.
3. Clique sur **Commit changes**.

✅ C'est terminé : le code de ton projet est sur GitHub.

> Alternative si l'upload ne marche pas : **Add file ▸ Create new file**, nomme-le `index.html`, puis colle-colle tout le code du fichier `index.html` téléchargé ici, puis **Commit changes**. Répète pour `RAPPORT.md`.

### 3. (Optionnel) Mettre le simulateur en ligne avec GitHub Pages
1. Onglet **Settings** du dépôt ▸ menu **Pages** (à gauche).
2. **Source : Deploy from a branch** — **Branch : `main` / (root)** ▸ **Save**.
3. Après ~1 minute, ton application est accessible à :
   `https://TON-PSEUDO.github.io/projet5-quart-onde/`
   PSEUDO = ton nom d'utilisateur GitHub. Parfait pour la démonstration orale.

---

## Méthode B — Commandes Git (terminal)

Si tu as téléchargé et décompressé l'archive du projet sur ton ordinateur :

```bash
cd projet5-quart-onde

git init -b main
git add .
git commit -m "Projet 5 - Transformateur quart d'onde (GSR)"

# Remplace TON-PSEUDO par ton nom d'utilisateur GitHub
git remote add origin https://github.com/TON-PSEUDO/projet5-quart-onde.git
git push -u origin main
```

GitHub demandera une authentification : le « mot de passe » à saisir est un **Personal Access Token**, pas ton mot de passe habituel :

GitHub → icône de profil → **Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token** → nom `Projet 5` → coche **repo** → **Generate token** → copie le token et colle-le quand le terminal le demande.

**Plus simple que le terminal :** installe **GitHub Desktop** (https://desktop.github.com), connecte-toi, **File ▸ Add Local Repository…**, choisis le dossier `projet5-quart-onde`, puis **Publish repository**. Aucun token nécessaire.

---

## Mettre à jour le projet plus tard

Avec Git :

```bash
git add .
git commit -m "MAJ du simulateur"
git push
```

Avec le site web : ouvre le fichier sur GitHub, clique sur le crayon ✏️, modifie, puis **Commit changes**.
GitHub Pages redéploie automatiquement la nouvelle version.

## Dépannage rapide

| Problème | Solution |
|---|---|
| `Repository not found` au push | L'URL est fausse ou le dépôt n'existe pas encore. Vérifie : `git remote -v`, et que tu as bien créé le dépôt vide à l'étape 1. |
| `failed to push some refs` | Tu as coché « Add a README » à la création. Exécute `git pull origin main --allow-unrelated-histories`, résous le conflit, puis `git push`. |
| La page GitHub Pages affiche le code au lieu du simulateur | Dans **Settings ▸ Pages**, la branche doit être `main` et le dossier `(root)`. |
| Le titre/formules du README s'affichent mal | Normal en aperçu local : ils se rendent correctement sur github.com. |
