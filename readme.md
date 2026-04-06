# 🎥 YouTube Auto Title & Thumbnail Updater

Ce script Python permet de **mettre à jour automatiquement le titre et la miniature d’une vidéo YouTube** en fonction de son nombre de vues.

Il récupère les statistiques d’une vidéo et :

* met à jour le **titre dynamiquement** (ex : "Elle va faire 1 234 vues pour être précis")
* génère une **miniature personnalisée** avec le nombre de vues
* met à jour la miniature uniquement si nécessaire
* exécute le processus en boucle (toutes les X minutes)

---

## ⚙️ Fonctionnalités

- 🔄 Récupère automatiquement le nombre de vues d’une vidéo
- ✏️ Met à jour le titre dynamiquement
- 🧠 Génère une prédiction du type :  
  **"Cette vidéo va faire X vues pour être précis"**
- 🎨 Crée une miniature stylisée :
  - texte centré et adaptatif
  - couleurs dynamiques (jaune / orange / bleu)
  - glow + contour
  - bandeau sombre pour lisibilité
- ⚡ Rafraîchissement automatique toutes les X minutes
- 🧩 Système de paliers (100, 1K, 10K, 1M…)

🖼️ Style de miniature

Structure :

CETTE VIDÉO VA FAIRE
12,3K
vues pour être précis

Avec :

🔥 Glow orange
🎯 Gros chiffre central
🌑 Overlay sombre
🎨 Couleurs contrastées

---

## 📦 Prérequis

* Python 3.8+
* Un compte Google avec une chaîne YouTube
* Accès à l’API YouTube Data v3

---

## 🔑 Configuration Google Cloud (OBLIGATOIRE)

Avant d’exécuter le script, tu dois configurer l’accès à l’API YouTube.

### 1. Créer un projet Google Cloud

👉 [https://console.cloud.google.com/](https://console.cloud.google.com/)

---

### 2. Activer l’API YouTube Data v3

Dans :

* **APIs & Services → Library**
* Cherche : **YouTube Data API v3**
* Clique sur **Enable**

---

### 3. Configurer l’écran de consentement OAuth

* Aller dans **OAuth consent screen**
* Choisir **External** (ou Internal si GSuite)
* Ajouter ton email comme utilisateur test

---

### 4. Créer un OAuth Client ID

* Aller dans **Credentials**
* Cliquer sur **Create Credentials → OAuth Client ID**
* Type : **Desktop App**
* Télécharger le fichier `credentials.json`

👉 Place ce fichier à la racine du projet

---

## 🔐 Génération du token

lancer :

```bash
python generate_token.py
```

👉 Une fenêtre navigateur s’ouvre → connecte-toi → autorise l’accès
👉 Un fichier `token.pickle` sera créé

---

## 📁 Structure du projet

```
project/
│
├── script.py
├── generate_token.py
├── credentials.json
├── token.pickle
├── background.jpg (optionnel)
├── arialbd.ttf (optionnel)
└── requirements.txt
```

---

## 📥 Installation

Créer un environnement virtuel :

```bash
python -m venv .venv
source .venv/bin/activate  # macOS / Linux
.venv\Scripts\activate     # Windows
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

---

## ▶️ Lancer le script

```bash
python script.py
```

Le script va :

1. Lire le nombre de vues
2. Mettre à jour le titre
3. Générer une miniature
4. Upload la miniature si nécessaire
5. Attendre X minutes
6. Recommencer

---



## ⚠️ Important

### ❗ Ne pas oublier

* Activer **YouTube Data API v3** dans Google Cloud
* Avoir un `credentials.json`
* Générer un `token.pickle`

---

### 🔒 Sécurité

Ne JAMAIS commit :

```
credentials.json
token.pickle
token_2.pickle
```

Ajoute à `.gitignore` :

```gitignore
credentials.json
token.pickle
token_2.pickle
.venv/
```

---

## ⚙️ Configuration dans le script

Variables modifiables :

```python
SOURCE_VIDEO_ID = "..."
DEST_VIDEO_ID = "..."

ATTENTE_MINUTES = 8

X_COORD = 730
Y_COORD = 250
TAILLE_POLICE = 120
```

---

## 🎨 Personnalisation

### Fond de miniature

* Ajoute un fichier `background.jpg`
* Sinon un fond gris sera utilisé

### Police

* Ajoute `arialbd.ttf` pour un rendu propre
* Sinon une police par défaut sera utilisée

---

## 🚀 Améliorations possibles

* Support multi-vidéos
* Dashboard web de monitoring
* Historique des vues
* Génération IA de miniatures
* Déploiement sur serveur (cron / Docker)

---

## 🧠 Résumé

Ce projet automatise complètement la mise à jour d’une vidéo YouTube en fonction de ses performances, ce qui est puissant pour :

* growth hacking
* contenu viral
* automatisation marketing

