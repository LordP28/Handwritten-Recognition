"""
Script d'entraînement pour la reconnaissance de chiffres et lettres manuscrits
Supporte 62 classes (EMNIST ByClass):
- 0-9 (chiffres)
- A-Z (lettres majuscules) 
- a-z (lettres minuscules)
"""
import numpy as np
import os
from PIL import Image
import time
import pickle

# Fichier de sortie du modèle
MODEL_FILE = 'alphanumeric_model.pkl'

# Configuration
TRAIN_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'train_data')
MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# EMNIST ByClass: 62 classes
# Labels 0-9: chiffres 0-9
# Labels 10-35: lettres A-Z (majuscules)
# Labels 36-61: lettres a-z (minuscules)
CLASSES = (
    [str(i) for i in range(10)] +                       # 0-9 (10 classes)
    [chr(i) for i in range(ord('A'), ord('Z') + 1)] +   # A-Z (26 classes)
    [chr(i) for i in range(ord('a'), ord('z') + 1)]     # a-z (26 classes)
)
NUM_CLASSES = len(CLASSES)  # 62 classes


def softmax(x):
    """Fonction softmax pour la sortie"""
    e_x = np.exp(x - np.max(x, axis=0, keepdims=True))
    return e_x / e_x.sum(axis=0, keepdims=True)


def tanh_derivative(x):
    """Dérivée de la fonction tanh"""
    return 1 - np.tanh(x)**2


def one_hot(y, num_classes):
    """Convertit les labels en représentation one-hot"""
    one_hot_y = np.zeros((y.size, num_classes))
    one_hot_y[np.arange(y.size), y] = 1
    return one_hot_y


def load_images_from_folder(folder_path, label):
    """
    Charge toutes les images d'un dossier et retourne les données et labels
    """
    images = []
    labels = []
    
    if not os.path.exists(folder_path):
        print(f"  Dossier non trouvé: {folder_path}")
        return np.array([]), np.array([])
    
    valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')
    
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(valid_extensions):
            filepath = os.path.join(folder_path, filename)
            try:
                # Ouvrir et prétraiter l'image
                img = Image.open(filepath).convert('L')  # Niveaux de gris
                img = img.resize((28, 28), Image.Resampling.LANCZOS)
                img_array = np.array(img)
                
                # Inverser si fond blanc
                if np.mean(img_array) > 127:
                    img_array = 255 - img_array
                
                # Aplatir
                images.append(img_array.flatten())
                labels.append(label)
            except Exception as e:
                print(f"  Erreur lors du chargement de {filename}: {e}")
    
    return np.array(images), np.array(labels)


def load_training_data():
    """
    Charge toutes les données d'entraînement depuis le dossier train_data
    Structure attendue: train_data/0/, train_data/1/, ..., train_data/A/, train_data/B/, ...
    """
    print("Chargement des données d'entraînement...")
    
    all_images = []
    all_labels = []
    
    for idx, class_name in enumerate(CLASSES):
        folder_path = os.path.join(TRAIN_DATA_DIR, class_name)
        print(f"  Chargement de la classe '{class_name}' (index {idx})...")
        
        images, labels = load_images_from_folder(folder_path, idx)
        
        if len(images) > 0:
            all_images.append(images)
            all_labels.append(labels)
            print(f"    -> {len(images)} images chargées")
        else:
            print(f"    -> Aucune image trouvée")
    
    if len(all_images) == 0:
        return None, None
    
    X = np.vstack(all_images)
    y = np.concatenate(all_labels)
    
    # Mélanger les données
    indices = np.random.permutation(len(X))
    X = X[indices]
    y = y[indices]
    
    print(f"\nTotal: {len(X)} images chargées pour {NUM_CLASSES} classes")
    
    return X, y


def load_emnist_data():
    """
    Charge les données EMNIST (62 classes: 0-9, A-Z, a-z)
    """
    print("Chargement des données EMNIST...")
    
    try:
        train_images = np.load(os.path.join(PROJECT_DIR, 'emnist_train_images.npy'))
        train_labels = np.load(os.path.join(PROJECT_DIR, 'emnist_train_labels.npy'))
        
        # Aplatir les images
        X = train_images.reshape(train_images.shape[0], -1)
        y = train_labels
        
        print(f"  -> {len(X)} images EMNIST chargées (62 classes)")
        
        # Afficher la distribution des classes
        unique, counts = np.unique(y, return_counts=True)
        print(f"  -> Classes: {len(unique)} (min: {counts.min()}, max: {counts.max()} images/classe)")
        
        return X, y
    except FileNotFoundError:
        print("  -> Fichiers EMNIST non trouvés!")
        print("  -> Exécutez d'abord: python download_emnist.py")
        return None, None


def init_params(input_size, hidden_units, output_size):
    """Initialise les paramètres du réseau de neurones"""
    # Initialisation Xavier/He pour de meilleures performances
    w1 = np.random.randn(hidden_units, input_size) * np.sqrt(2.0 / input_size)
    b1 = np.zeros((hidden_units, 1))
    w2 = np.random.randn(output_size, hidden_units) * np.sqrt(2.0 / hidden_units)
    b2 = np.zeros((output_size, 1))
    return w1, b1, w2, b2


def forward_propagation(X, params):
    """Propagation avant"""
    w1, b1, w2, b2 = params
    
    Z1 = w1.dot(X) + b1
    A1 = np.tanh(Z1)
    Z2 = w2.dot(A1) + b2
    A2 = softmax(Z2)
    
    return Z1, A1, Z2, A2


def compute_cost(y, A2):
    """Calcule le coût (cross-entropy pour softmax)"""
    m = y.shape[1]
    epsilon = 1e-15
    cost = -np.sum(y * np.log(A2 + epsilon)) / m
    return cost


def back_propagation(X, y, cache, params):
    """Rétropropagation (softmax + cross-entropy)"""
    m = X.shape[1]
    
    w1, b1, w2, b2 = params
    Z1, A1, Z2, A2 = cache
    
    # Pour softmax + cross-entropy, le gradient est simplement A2 - y
    dZ2 = A2 - y
    dw2 = dZ2.dot(A1.T) / m
    db2 = np.sum(dZ2, axis=1, keepdims=True) / m
    
    dZ1 = w2.T.dot(dZ2) * (1 - A1**2)  # Dérivée de tanh
    dw1 = dZ1.dot(X.T) / m
    db1 = np.sum(dZ1, axis=1, keepdims=True) / m
    
    return dw1, db1, dw2, db2


def update_params(params, grads, learning_rate):
    """Met à jour les paramètres"""
    w1, b1, w2, b2 = params
    dw1, db1, dw2, db2 = grads
    
    w1 = w1 - learning_rate * dw1
    b1 = b1 - learning_rate * db1
    w2 = w2 - learning_rate * dw2
    b2 = b2 - learning_rate * db2
    
    return w1, b1, w2, b2


def get_predictions(A2):
    """Obtient les prédictions à partir des sorties"""
    return np.argmax(A2, axis=0)


def get_accuracy(predictions, labels):
    """Calcule la précision"""
    return np.sum(predictions == labels) / labels.size


def train(X, y, labels, hidden_units=128, epochs=500, learning_rate=0.5):
    """
    Entraîne le modèle
    
    Args:
        X: Données d'entrée (784, m) - déjà transposées
        y: Labels one-hot (num_classes, m) - déjà transposés
        labels: Labels originaux pour calculer l'accuracy
        hidden_units: Nombre de neurones dans la couche cachée
        epochs: Nombre d'époques
        learning_rate: Taux d'apprentissage
    """
    input_size = X.shape[0]  # 784
    output_size = y.shape[0]  # 36
    
    print(f"\nConfiguration du modèle:")
    print(f"  - Taille d'entrée: {input_size}")
    print(f"  - Neurones cachés: {hidden_units}")
    print(f"  - Classes de sortie: {output_size}")
    print(f"  - Époques: {epochs}")
    print(f"  - Learning rate: {learning_rate}")
    
    params = init_params(input_size, hidden_units, output_size)
    
    n_print = max(1, epochs // 20)
    start_time = time.time()
    
    print(f"\nDébut de l'entraînement...")
    print("-" * 60)
    
    for i in range(epochs):
        # Forward propagation
        cache = forward_propagation(X, params)
        A2 = cache[3]
        
        # Calcul du coût
        cost = compute_cost(y, A2)
        
        # Backpropagation
        grads = back_propagation(X, y, cache, params)
        
        # Mise à jour des paramètres
        params = update_params(params, grads, learning_rate)
        
        # Affichage périodique
        if (i + 1) % n_print == 0:
            predictions = get_predictions(A2)
            accuracy = get_accuracy(predictions, labels)
            print(f"Époque {i+1:4d}/{epochs} | Coût: {cost:.6f} | Précision: {accuracy*100:.2f}%")
    
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    print("-" * 60)
    print(f"Entraînement terminé en {elapsed_time:.2f} secondes")
    
    # Précision finale
    cache = forward_propagation(X, params)
    predictions = get_predictions(cache[3])
    final_accuracy = get_accuracy(predictions, labels)
    print(f"Précision finale: {final_accuracy*100:.2f}%")
    
    return params


def save_model(params):
    """Sauvegarde le modèle au format pickle pour app.py"""
    w1, b1, w2, b2 = params
    
    # Créer le label_map et reverse_map
    label_map = {char: idx for idx, char in enumerate(CLASSES)}
    reverse_map = {idx: char for idx, char in enumerate(CLASSES)}
    
    # Structure attendue par app.py
    model_data = {
        'params': (w1, b1, w2, b2),
        'label_map': label_map,
        'reverse_map': reverse_map
    }
    
    # Sauvegarder en pickle
    model_path = os.path.join(MODEL_DIR, MODEL_FILE)
    with open(model_path, 'wb') as f:
        pickle.dump(model_data, f)
    
    print(f"\n✅ Modèle sauvegardé: {model_path}")
    print(f"   - Classes: {len(CLASSES)}")
    print(f"   - Format: pickle (.pkl)")


def main():
    print("=" * 60)
    print("ENTRAÎNEMENT DU MODÈLE DE RECONNAISSANCE")
    print("Chiffres (0-9) + Majuscules (A-Z) + Minuscules (a-z)")
    print("62 classes - Dataset EMNIST")
    print("=" * 60)
    
    # Charger les données EMNIST (priorité)
    X, y = load_emnist_data()
    
    if X is None:
        print("\n⚠️  EMNIST non trouvé, tentative avec données personnalisées...")
        X, y = load_training_data()
    
    if X is None:
        print("\n❌ ERREUR: Aucune donnée d'entraînement trouvée!")
        print("Exécutez d'abord: python download_emnist.py")
        return
    
    # Normaliser les données
    X = X / 255.0
    
    # Transposer pour le format attendu (features, samples)
    X = X.T
    
    # Convertir en one-hot
    y_one_hot = one_hot(y.astype(int), NUM_CLASSES).T
    
    print(f"\nDimensions des données:")
    print(f"  X: {X.shape}")
    print(f"  y: {y_one_hot.shape}")
    
    # Entraîner le modèle
    params = train(
        X, 
        y_one_hot, 
        y.astype(int),
        hidden_units=256,  # Neurones pour 62 classes
        epochs=1000,
        learning_rate=0.5  # Learning rate stable pour EMNIST Balanced
    )
    
    # Sauvegarder le modèle
    save_model(params)
    
    print("\n" + "=" * 60)
    print("✅ ENTRAÎNEMENT TERMINÉ!")
    print("Vous pouvez maintenant lancer le serveur avec: python app.py")
    print("=" * 60)


if __name__ == '__main__':
    main()
