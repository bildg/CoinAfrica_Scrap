### CoinAfrica Scrap — Application Streamlit

Cette application Streamlit permet de **scraper des annonces CoinAfrica** (voitures et montres connectées) sur plusieurs pages, puis d’explorer et télécharger les données sous forme de CSV.

---

### 1. Contenu du projet

- `coin_africa_scrap_app.py` : script principal Streamlit.
- `style.css` : petit fichier de style pour les boutons / titres.
- `requirements.txt` : dépendances minimales de l’application.

---

### 2. Lancer l’application en local

1. **Créer / activer un environnement virtuel (recommandé)**  
   À la racine du projet (par exemple dans `d:\WebScrap`) :

   ```bash
   python -m venv venv
   venv\Scripts\Activate.ps1   # PowerShell sous Windows
   ```

2. **Installer les dépendances**

   Depuis la racine du projet (là où se trouve aussi un `requirements.txt` global éventuel) :

   ```bash
   python -m pip install -r CoinAfrica_Scrap/requirements.txt
   ```

3. **Lancer l’application Streamlit**

   ```bash
   streamlit run CoinAfrica_Scrap/coin_africa_scrap_app.py
   ```

4. Ouvrir le navigateur sur `http://localhost:8501` si la page ne s’ouvre pas automatiquement.

---

### 3. Du dépôt Git au site en ligne (déploiement Streamlit Cloud)

#### 3.1. Préparer le dépôt Git et GitHub

1. Initialiser un dépôt Git à la racine de votre projet (par exemple `d:\WebScrap`) :

   ```bash
   git init
   git add .
   git commit -m "CoinAfrica Scrap - première version"
   ```

2. Sur GitHub, créer un **nouveau repository** (vide), par exemple `coin-africa-scrap`.

3. Lier le dépôt local au dépôt distant :

   ```bash
   git remote add origin https://github.com/<votre_user>/coin-africa-scrap.git
   git push -u origin main
   ```

   (Adapter le nom de la branche : `main` ou `master` selon votre configuration.)

---

#### 3.2. Déployer sur Streamlit Community Cloud

1. Aller sur **Streamlit Community Cloud** (`https://streamlit.io/cloud`) et se connecter avec son compte GitHub.

2. Cliquer sur **“New app”** puis sélectionner :
   - le **repository GitHub** (`coin-africa-scrap`),
   - la **branche** (souvent `main`),
   - le **fichier principal** : `CoinAfrica_Scrap/coin_africa_scrap_app.py`.

3. Vérifier que le fichier `CoinAfrica_Scrap/requirements.txt` est bien présent ; Streamlit l’utilisera pour installer :

   ```text
   streamlit
   pandas
   requests
   beautifulsoup4
   ```

4. Lancer le déploiement : Streamlit va cloner le repo, créer un environnement virtuel, installer les paquets et exécuter `coin_africa_scrap_app.py`.

5. À la fin, une **URL publique** est fournie (par exemple `https://votre-app.streamlit.app`) que vous pouvez partager.

---

### 4. Vue d’ensemble fonctionnelle

- **Sources** : CoinAfrica — catégories « Voitures » et « Montres connectées et GPS ».
- **Paramètres utilisateur** :
  - choix de la source à scraper,
  - choix de l’intervalle de pages (`page_debut`, `page_fin`).
- **Sortie** :
  - affichage de la taille du DataFrame,
  - aperçu des annonces dans un tableau interactif,
  - téléchargement des données en CSV.

