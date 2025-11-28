# HandWritten AI - Reconnaissance d'écriture manuscrite

Une application web moderne de reconnaissance d'écriture manuscrite utilisant React et l'IA pour identifier les chiffres et les lettres avec précision.

## Fonctionnalités

- Interface utilisateur moderne et réactive
- Téléchargement d'images de chiffres et lettres manuscrits
- Affichage des résultats de prédiction en temps réel
- Thème sombre par défaut avec support du mode clair
- Design entièrement responsive
- Animations fluides avec Framer Motion

## Technologies utilisées

- **Frontend**:
  - React 18
  - Vite
  - Tailwind CSS
  - Framer Motion (animations)
  - React Icons

- **Backend (à implémenter)**:
  - Python avec FastAPI/Flask
  - Modèle d'IA pour la reconnaissance d'écriture

## Prérequis

- Node.js (version 16 ou supérieure)
- npm (version 7 ou supérieure) ou yarn

## Installation

1. Cloner le dépôt :
   ```bash
   git clone [URL_DU_REPO]
   cd project3_react
   ```

2. Installer les dépendances :
   ```bash
   npm install
   # ou
   yarn
   ```

3. Démarrer le serveur de développement :
   ```bash
   npm run dev
   # ou
   yarn dev
   ```

4. Ouvrir [http://localhost:3000](http://localhost:3000) dans votre navigateur.

## Structure du projet

```
project3_react/
├── public/                  # Fichiers statiques
├── src/
│   ├── assets/             # Images, polices, etc.
│   ├── components/         # Composants React
│   │   ├── features/       # Composants spécifiques aux fonctionnalités
│   │   ├── layout/         # Composants de mise en page (Header, Footer, etc.)
│   │   └── ui/             # Composants d'interface utilisateur réutilisables
│   ├── pages/              # Pages de l'application
│   ├── styles/             # Fichiers de style globaux
│   ├── App.jsx             # Composant racine
│   └── main.jsx            # Point d'entrée de l'application
├── .eslintrc.js            # Configuration ESLint
├── .gitignore
├── index.html
├── package.json
├── postcss.config.js       # Configuration PostCSS
├── README.md
├── tailwind.config.js      # Configuration Tailwind CSS
└── vite.config.js          # Configuration Vite
```

## Personnalisation

### Thèmes

L'application utilise Tailwind CSS avec un thème personnalisé. Vous pouvez modifier les couleurs, les polices et d'autres paramètres dans le fichier `tailwind.config.js`.

### Variables d'environnement

Créez un fichier `.env` à la racine du projet pour définir les variables d'environnement :

```env
VITE_API_URL=http://localhost:8000
# Autres variables d'environnement...
```

## Déploiement

Pour créer une version de production optimisée :

```bash
npm run build
# ou
yarn build
```

Cela générera un dossier `dist` contenant les fichiers optimisés pour la production.

## Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## Auteur

[Votre nom] - [votre.email@exemple.com]
