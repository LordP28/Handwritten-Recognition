"""
Flask API pour la reconnaissance de chiffres et lettres manuscrits
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from PIL import Image
import io
import os

app = Flask(__name__)
CORS(app)  # Permet les requêtes cross-origin depuis React

# Chemin vers les fichiers du modèle
MODEL_DIR = os.path.dirname(os.path.abspath(__file__))

# Classes: 0-9 puis A-Z (36 classes total)
CLASSES = [str(i) for i in range(10)] + [chr(i) for i in range(ord('A'), ord('Z') + 1)]

# Variables globales pour les paramètres du modèle
model_params = None


def sigmoid(x):
    """Fonction sigmoid"""
    return 1 / (1 + np.exp(-np.clip(x, -500, 500)))


def load_model():
    """Charge les paramètres du modèle entraîné"""
    global model_params
    try:
        w1 = np.load(os.path.join(MODEL_DIR, 'model_w1.npy'))
        b1 = np.load(os.path.join(MODEL_DIR, 'model_b1.npy'))
        w2 = np.load(os.path.join(MODEL_DIR, 'model_w2.npy'))
        b2 = np.load(os.path.join(MODEL_DIR, 'model_b2.npy'))
        model_params = [w1, b1, w2, b2]
        print(f"Modèle chargé avec succès!")
        print(f"  - w1 shape: {w1.shape}")
        print(f"  - w2 shape: {w2.shape}")
        return True
    except FileNotFoundError as e:
        print(f"Erreur: Fichiers du modèle non trouvés. Veuillez d'abord entraîner le modèle.")
        print(f"  Détail: {e}")
        return False


def preprocess_image(image_bytes):
    """
    Prétraite une image pour la prédiction
    - Convertit en niveaux de gris
    - Redimensionne en 28x28
    - Normalise les valeurs entre 0 et 1
    - Aplatit en vecteur de 784 éléments
    """
    # Ouvrir l'image
    image = Image.open(io.BytesIO(image_bytes))
    
    # Convertir en niveaux de gris
    image = image.convert('L')
    
    # Redimensionner en 28x28
    image = image.resize((28, 28), Image.Resampling.LANCZOS)
    
    # Convertir en array numpy
    img_array = np.array(image)
    
    # Inverser si fond blanc (MNIST a fond noir)
    # Si la moyenne est > 127, on considère que c'est un fond blanc
    if np.mean(img_array) > 127:
        img_array = 255 - img_array
    
    # Normaliser entre 0 et 1
    img_array = img_array / 255.0
    
    # Aplatir en vecteur colonne (784, 1)
    img_vector = img_array.flatten().reshape(-1, 1)
    
    return img_vector


def predict(image_vector):
    """
    Effectue une prédiction avec le modèle
    """
    if model_params is None:
        return None, 0.0
    
    w1, b1, w2, b2 = model_params
    
    # Forward propagation
    Z1 = w1.dot(image_vector) + b1
    A1 = np.tanh(Z1)
    Z2 = w2.dot(A1) + b2
    A2 = sigmoid(Z2)
    
    # Obtenir la prédiction
    predicted_index = np.argmax(A2)
    confidence = float(A2[predicted_index, 0])
    
    # Convertir l'index en classe
    predicted_class = CLASSES[predicted_index]
    
    return predicted_class, confidence


@app.route('/api/health', methods=['GET'])
def health_check():
    """Vérifie que l'API fonctionne"""
    model_loaded = model_params is not None
    return jsonify({
        'status': 'ok',
        'model_loaded': model_loaded,
        'classes_count': len(CLASSES),
        'classes': CLASSES
    })


@app.route('/api/predict', methods=['POST'])
def predict_image():
    """
    Endpoint pour prédire un chiffre ou une lettre à partir d'une image
    """
    if model_params is None:
        return jsonify({
            'success': False,
            'error': 'Modèle non chargé. Veuillez d\'abord entraîner le modèle.'
        }), 500
    
    if 'image' not in request.files:
        return jsonify({
            'success': False,
            'error': 'Aucune image fournie'
        }), 400
    
    file = request.files['image']
    
    if file.filename == '':
        return jsonify({
            'success': False,
            'error': 'Nom de fichier vide'
        }), 400
    
    try:
        # Lire l'image
        image_bytes = file.read()
        
        # Prétraiter l'image
        image_vector = preprocess_image(image_bytes)
        
        # Faire la prédiction
        predicted_class, confidence = predict(image_vector)
        
        return jsonify({
            'success': True,
            'prediction': predicted_class,
            'confidence': confidence,
            'type': 'digit' if predicted_class.isdigit() else 'letter'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/classes', methods=['GET'])
def get_classes():
    """Retourne la liste des classes supportées"""
    return jsonify({
        'classes': CLASSES,
        'digits': CLASSES[:10],
        'letters': CLASSES[10:]
    })


if __name__ == '__main__':
    print("=" * 50)
    print("Démarrage du serveur Flask...")
    print("=" * 50)
    
    # Charger le modèle au démarrage
    if load_model():
        print("Modèle prêt pour les prédictions!")
    else:
        print("ATTENTION: Le modèle n'est pas chargé.")
        print("Exécutez d'abord 'python train_model.py' pour entraîner le modèle.")
    
    print("=" * 50)
    print("API disponible sur http://localhost:5000")
    print("=" * 50)
    
    app.run(debug=True, host='localhost', port=5000)
