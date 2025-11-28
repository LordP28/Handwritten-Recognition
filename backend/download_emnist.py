"""
Script pour convertir les fichiers EMNIST .gz en .npy
- 10 chiffres (0-9)
- 26 lettres majuscules (A-Z)  
- 26 lettres minuscules (a-z)
= 62 classes total

Placez les fichiers .gz dans le dossier 'gzip/' du projet
"""
import numpy as np
import os
import gzip
import struct

print("=" * 60)
print("CONVERSION DES FICHIERS EMNIST")
print("=" * 60)

# Répertoires
BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(BACKEND_DIR)
GZIP_DIR = os.path.join(BACKEND_DIR, 'gzip')  # gzip est dans backend/

# Fichiers attendus (EMNIST ByClass - 62 classes)
FILES = {
    'train_images': 'emnist-byclass-train-images-idx3-ubyte.gz',
    'train_labels': 'emnist-byclass-train-labels-idx1-ubyte.gz',
    'test_images': 'emnist-byclass-test-images-idx3-ubyte.gz',
    'test_labels': 'emnist-byclass-test-labels-idx1-ubyte.gz'
}

def read_idx_gz(filepath):
    """Lit un fichier IDX compressé en gzip"""
    print(f"   Lecture de {os.path.basename(filepath)}...")
    
    with gzip.open(filepath, 'rb') as f:
        # Lire le magic number
        magic = struct.unpack('>I', f.read(4))[0]
        
        if magic == 2051:  # Images (magic number pour images)
            num_items = struct.unpack('>I', f.read(4))[0]
            rows = struct.unpack('>I', f.read(4))[0]
            cols = struct.unpack('>I', f.read(4))[0]
            data = np.frombuffer(f.read(), dtype=np.uint8)
            data = data.reshape(num_items, rows, cols)
            print(f"      -> {num_items} images ({rows}x{cols})")
            
        elif magic == 2049:  # Labels (magic number pour labels)
            num_items = struct.unpack('>I', f.read(4))[0]
            data = np.frombuffer(f.read(), dtype=np.uint8)
            print(f"      -> {num_items} labels")
            
        else:
            raise ValueError(f"Magic number invalide: {magic}")
    
    return data

# Vérifier que le dossier gzip existe
if not os.path.exists(GZIP_DIR):
    print(f"\n❌ ERREUR: Dossier '{GZIP_DIR}' non trouvé!")
    print(f"\nCréez le dossier 'gzip' et placez-y les fichiers:")
    for name, filename in FILES.items():
        print(f"   - {filename}")
    exit(1)

# Vérifier que tous les fichiers existent
print(f"\n📂 Vérification des fichiers dans {GZIP_DIR}...")
missing = []
for name, filename in FILES.items():
    filepath = os.path.join(GZIP_DIR, filename)
    if os.path.exists(filepath):
        size_mb = os.path.getsize(filepath) / (1024 * 1024)
        print(f"   ✅ {filename} ({size_mb:.1f} MB)")
    else:
        print(f"   ❌ {filename} - MANQUANT!")
        missing.append(filename)

if missing:
    print(f"\n❌ ERREUR: {len(missing)} fichier(s) manquant(s)!")
    exit(1)

# Lire les fichiers
print("\n📖 Lecture des fichiers...")

train_images = read_idx_gz(os.path.join(GZIP_DIR, FILES['train_images']))
train_labels = read_idx_gz(os.path.join(GZIP_DIR, FILES['train_labels']))
test_images = read_idx_gz(os.path.join(GZIP_DIR, FILES['test_images']))
test_labels = read_idx_gz(os.path.join(GZIP_DIR, FILES['test_labels']))

# Les images EMNIST sont transposées par rapport à MNIST, il faut les corriger
print("\n🔄 Correction de l'orientation des images...")
train_images_fixed = np.array([np.transpose(img) for img in train_images])
test_images_fixed = np.array([np.transpose(img) for img in test_images])

# Statistiques
print(f"\n📊 Statistiques EMNIST ByClass:")
print(f"   - Images d'entraînement: {train_images_fixed.shape}")
print(f"   - Images de test: {test_images_fixed.shape}")
print(f"   - Classes uniques: {len(np.unique(train_labels))}")
print(f"   - Labels: 0-9 (chiffres), 10-35 (A-Z majuscules), 36-61 (a-z minuscules)")

# Sauvegarder en .npy
print("\n💾 Sauvegarde des fichiers .npy...")

np.save(os.path.join(PROJECT_DIR, 'emnist_train_images.npy'), train_images_fixed)
np.save(os.path.join(PROJECT_DIR, 'emnist_train_labels.npy'), train_labels)
np.save(os.path.join(PROJECT_DIR, 'emnist_test_images.npy'), test_images_fixed)
np.save(os.path.join(PROJECT_DIR, 'emnist_test_labels.npy'), test_labels)

print(f"   ✅ emnist_train_images.npy")
print(f"   ✅ emnist_train_labels.npy")
print(f"   ✅ emnist_test_images.npy")
print(f"   ✅ emnist_test_labels.npy")

print("\n" + "=" * 60)
print("✅ CONVERSION TERMINÉE!")
print("Vous pouvez maintenant lancer: python train_model.py")
print("=" * 60)
