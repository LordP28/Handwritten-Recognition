# Backend Flask - Reconnaissance de Chiffres et Lettres

API Flask pour la reconnaissance de chiffres (0-9) et lettres (A-Z) manuscrits.

## Installation

```bash
cd backend
pip install -r requirements.txt
```

## Structure des données d'entraînement

Placez vos images dans le dossier `train_data/` avec la structure suivante:

```
train_data/
├── 0/          # Images du chiffre 0
├── 1/          # Images du chiffre 1
├── ...
├── 9/          # Images du chiffre 9
├── A/          # Images de la lettre A (majuscules ET minuscules)
├── B/          # Images de la lettre B
├── ...
└── Z/          # Images de la lettre Z
```

**Format des images:**
- Taille: 28x28 pixels
- Format: PNG, JPG, BMP, GIF
- Fond: blanc ou noir (sera automatiquement normalisé)

## Entraînement du modèle

```bash
python train_model.py
```

Le script va:
1. Charger les données MNIST (si disponibles) pour les chiffres
2. Charger vos images personnalisées depuis `train_data/`
3. Entraîner un réseau de neurones à 2 couches
4. Sauvegarder les poids dans `model_w1.npy`, `model_b1.npy`, `model_w2.npy`, `model_b2.npy`

## Lancement du serveur

```bash
python app.py
```

Le serveur sera disponible sur `http://localhost:5000`

## Endpoints API

### GET /api/health
Vérifie l'état du serveur et du modèle.

### GET /api/classes
Retourne la liste des classes supportées (0-9, A-Z).

### POST /api/predict
Prédit un chiffre ou une lettre à partir d'une image.

**Request:**
- Content-Type: `multipart/form-data`
- Body: `image` (fichier image)

**Response:**
```json
{
  "success": true,
  "prediction": "A",
  "confidence": 0.95,
  "type": "letter"
}
```

## Architecture du modèle

- **Entrée**: 784 neurones (image 28x28 aplatie)
- **Couche cachée**: 128 neurones avec activation tanh
- **Sortie**: 36 neurones (10 chiffres + 26 lettres) avec activation sigmoid
