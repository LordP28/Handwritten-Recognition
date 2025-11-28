from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import numpy as np
import pickle
import io
import base64

app = Flask(__name__)
CORS(app)

# ===========================
# CONFIGURATION
# ===========================

MODEL_FILE = 'alphanumeric_model.pkl'
MODEL_DATA = None

# ===========================
# LOAD MODEL
# ===========================

def load_model():
    """Charge le modèle au démarrage"""
    global MODEL_DATA
    try:
        with open(MODEL_FILE, 'rb') as f:
            MODEL_DATA = pickle.load(f)
        print("✅ Modèle chargé avec succès!")
        print(f"   - Nombre de classes: {len(MODEL_DATA['label_map'])}")
        return True
    except FileNotFoundError:
        print(f"❌ ERREUR: Fichier {MODEL_FILE} introuvable!")
        print("   Veuillez d'abord entraîner le modèle avec: python train.py")
        return False
    except Exception as e:
        print(f"❌ Erreur lors du chargement du modèle: {e}")
        return False

# ===========================
# UTILITY FUNCTIONS
# ===========================

def softmax(x):
    """Fonction softmax"""
    e_x = np.exp(x - np.max(x, axis=0, keepdims=True))
    return e_x / e_x.sum(axis=0, keepdims=True)

def forward_propagation(X, params):
    """Propagation avant pour la prédiction"""
    w1, b1, w2, b2 = params
    
    Z1 = w1.dot(X) + b1
    A1 = np.tanh(Z1)
    Z2 = w2.dot(A1) + b2
    A2 = softmax(Z2)
    
    return A2

def preprocess_image(img, target_size=(28, 28)):
    """Prétraite une image pour la prédiction"""
    # Convertir en niveaux de gris
    img = img.convert('L')
    
    # Redimensionner à 28x28
    img = img.resize(target_size, Image.LANCZOS)
    
    # Convertir en array numpy
    img_array = np.array(img)
    
    # Normaliser (0-1)
    img_array = img_array / 255.0
    
    # Aplatir et transformer en colonne
    img_array = img_array.ravel().reshape(-1, 1)
    
    return img_array

def get_character_from_index(idx):
    """Convertit l'indice de prédiction en caractère"""
    if MODEL_DATA is None:
        return None
    
    reverse_map = MODEL_DATA['reverse_map']
    return reverse_map.get(idx, '?')

def predict_image(img):
    """Fait une prédiction sur une image"""
    if MODEL_DATA is None:
        raise Exception("Modèle non chargé")
    
    # Prétraiter
    processed_img = preprocess_image(img)
    
    # Prédire
    params = MODEL_DATA['params']
    A2 = forward_propagation(processed_img, params)
    
    # Obtenir l'indice avec la plus haute probabilité
    prediction_idx = int(np.argmax(A2, axis=0)[0])
    confidence = float(A2[prediction_idx, 0])
    
    # Convertir en caractère
    predicted_char = get_character_from_index(prediction_idx)
    
    # Top 5 prédictions
    top_indices = np.argsort(A2[:, 0])[-5:][::-1]
    top_predictions = [
        {
            'character': get_character_from_index(int(idx)),
            'confidence': float(A2[idx, 0])
        }
        for idx in top_indices
    ]
    
    return {
        'prediction': predicted_char,
        'confidence': confidence,
        'prediction_index': prediction_idx,
        'top_predictions': top_predictions 
    }


# ===========================
# API ROUTES
# ===========================

@app.route('/', methods=['GET'])
def home():
    """Page d'accueil de l'API"""
    if MODEL_DATA:
        stats = {
            'total_classes': len(MODEL_DATA['label_map']),
            'digits': len([k for k in MODEL_DATA['label_map'].keys() if k.isdigit()]),
            'uppercase': len([k for k in MODEL_DATA['label_map'].keys() if k.isupper()]),
            'lowercase': len([k for k in MODEL_DATA['label_map'].keys() if k.islower()])
        }
    else:
        stats = None
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>API Reconnaissance de Caractères</title>
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
            }}
            .container {{
                background: white;
                padding: 40px;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }}
            h1 {{
                color: #667eea;
                margin-bottom: 10px;
            }}
            .status {{
                display: inline-block;
                padding: 8px 16px;
                border-radius: 20px;
                font-weight: bold;
                margin: 20px 0;
            }}
            .status.ok {{
                background: #10b981;
                color: white;
            }}
            .status.error {{
                background: #ef4444;
                color: white;
            }}
            .endpoint {{
                background: #f3f4f6;
                padding: 15px;
                margin: 10px 0;
                border-radius: 10px;
                border-left: 4px solid #667eea;
            }}
            .method {{
                display: inline-block;
                padding: 4px 12px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 12px;
                margin-right: 10px;
            }}
            .get {{ background: #3b82f6; color: white; }}
            .post {{ background: #10b981; color: white; }}
            code {{
                background: #1f2937;
                color: #10b981;
                padding: 2px 8px;
                border-radius: 4px;
                font-family: 'Courier New', monospace;
            }}
            .stats {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
                gap: 15px;
                margin: 20px 0;
            }}
            .stat-card {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
            }}
            .stat-number {{
                font-size: 36px;
                font-weight: bold;
                margin: 10px 0;
            }}
            .stat-label {{
                font-size: 14px;
                opacity: 0.9;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔤 API Reconnaissance de Caractères</h1>
            <p>Intelligence Artificielle - Détection de chiffres et lettres</p>
            
            <div class="status {'ok' if MODEL_DATA else 'error'}">
                {'✅ Opérationnel' if MODEL_DATA else '❌ Modèle non chargé'}
            </div>
            
            {f'''
            <div class="stats">
                <div class="stat-card">
                    <div class="stat-number">{stats['total_classes']}</div>
                    <div class="stat-label">Classes totales</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{stats['digits']}</div>
                    <div class="stat-label">Chiffres (0-9)</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{stats['uppercase']}</div>
                    <div class="stat-label">Majuscules</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{stats['lowercase']}</div>
                    <div class="stat-label">Minuscules</div>
                </div>
            </div>
            ''' if stats else ''}
            
            <h2>📡 Endpoints disponibles</h2>
            
            <div class="endpoint">
                <span class="method get">GET</span>
                <code>/api/health</code>
                <p>Vérifier l'état de l'API</p>
            </div>
            
            <div class="endpoint">
                <span class="method get">GET</span>
                <code>/api/classes</code>
                <p>Obtenir la liste des classes reconnues</p>
            </div>
            
            <div class="endpoint">
                <span class="method post">POST</span>
                <code>/api/predict</code>
                <p>Prédire un caractère depuis une image (multipart/form-data)</p>
            </div>
            
            <div class="endpoint">
                <span class="method post">POST</span>
                <code>/api/predict-base64</code>
                <p>Prédire un caractère depuis une image base64</p>
            </div>
            
            <div class="endpoint">
                <span class="method post">POST</span>
                <code>/api/batch-predict</code>
                <p>Prédire plusieurs images en une seule requête</p>
            </div>
            
            <h2>🧪 Tester l'API</h2>
            <p>Avec curl :</p>
            <pre style="background: #1f2937; color: #10b981; padding: 15px; border-radius: 10px; overflow-x: auto;">curl http://localhost:5000/api/health

curl -X POST -F "file=@image.png" http://localhost:5000/api/predict</pre>
            
            <p style="margin-top: 30px; text-align: center; color: #6b7280;">
                Port: 5000
            </p>
        </div>
    </body>
    </html>
    """
    return html

@app.route('/api/health', methods=['GET'])
def health_check():
    """Vérifie l'état de l'API"""
    return jsonify({
        'status': 'ok' if MODEL_DATA else 'error',
        'message': 'API is running' if MODEL_DATA else 'Model not loaded',
        'model_loaded': MODEL_DATA is not None,
        'classes': len(MODEL_DATA['label_map']) if MODEL_DATA else 0
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    """Prédit le caractère d'une image uploadée"""
    if MODEL_DATA is None:
        return jsonify({
            'success': False,
            'error': 'Modèle non chargé. Veuillez entraîner le modèle d\'abord.'
        }), 503
    
    try:
        # Vérifier la présence du fichier
        if 'file' not in request.files:
            return jsonify({
                'success': False,
                'error': 'Aucun fichier fourni'
            }), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'Nom de fichier vide'
            }), 400
        
        # Lire et prédire
        img = Image.open(file.stream)
        result = predict_image(img)
        
        return jsonify({
            'success': True,
            **result
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/predict-base64', methods=['POST'])
def predict_base64():
    """Prédit à partir d'une image en base64"""
    if MODEL_DATA is None:
        return jsonify({
            'success': False,
            'error': 'Modèle non chargé'
        }), 503
    
    try:
        data = request.get_json()
        
        if 'image' not in data:
            return jsonify({
                'success': False,
                'error': 'Aucune donnée image fournie'
            }), 400
        
        # Décoder base64
        image_data = data['image']
        
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        image_bytes = base64.b64decode(image_data)
        img = Image.open(io.BytesIO(image_bytes))
        
        # Prédire
        result = predict_image(img)
        
        return jsonify({
            'success': True,
            **result
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/batch-predict', methods=['POST'])
def batch_predict():
    """Prédit plusieurs images en une seule requête"""
    if MODEL_DATA is None:
        return jsonify({
            'success': False,
            'error': 'Modèle non chargé'
        }), 503
    
    try:
        files = request.files.getlist('files')
        
        if not files:
            return jsonify({
                'success': False,
                'error': 'Aucun fichier fourni'
            }), 400
        
        results = []
        
        for file in files:
            try:
                img = Image.open(file.stream)
                result = predict_image(img)
                
                results.append({
                    'filename': file.filename,
                    'success': True,
                    **result
                })
            except Exception as e:
                results.append({
                    'filename': file.filename,
                    'success': False,
                    'error': str(e)
                })
        
        return jsonify({
            'success': True,
            'total': len(files),
            'results': results
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/classes', methods=['GET'])
def get_classes():
    """Retourne la liste des classes reconnues"""
    if MODEL_DATA is None:
        return jsonify({
            'success': False,
            'error': 'Modèle non chargé'
        }), 503
    
    classes = sorted(MODEL_DATA['label_map'].keys())
    
    return jsonify({
        'success': True,
        'total': len(classes),
        'classes': classes,
        'categories': {
            'digits': [c for c in classes if c.isdigit()],
            'uppercase': [c for c in classes if c.isupper()],
            'lowercase': [c for c in classes if c.islower()]
        }
    })

# ===========================
# ERROR HANDLERS
# ===========================

@app.errorhandler(404)
def not_found(e):
    return jsonify({
        'success': False,
        'error': 'Endpoint non trouvé'
    }), 404

@app.errorhandler(500)
def internal_error(e):
    return jsonify({
        'success': False,
        'error': 'Erreur interne du serveur'
    }), 500

# ===========================
# RUN SERVER
# ===========================

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🚀 DÉMARRAGE DE L'API DE RECONNAISSANCE DE CARACTÈRES")
    print("=" * 60)
    
    if load_model():
        print("=" * 60)
        print("📡 Serveur accessible sur: http://localhost:5000")
        print("\nEndpoints disponibles:")
        print("  - GET  /api/health          : Vérifier l'état de l'API")
        print("  - GET  /api/classes         : Liste des classes")
        print("  - POST /api/predict         : Prédire une image")
        print("  - POST /api/predict-base64  : Prédire (base64)")
        print("  - POST /api/batch-predict   : Prédire plusieurs images")
        print("=" * 60 + "\n")
        
        # IMPORTANT: use_reloader=False pour éviter les erreurs dans Jupyter
        # Si vous lancez depuis le terminal, vous pouvez mettre debug=True
        app.run(debug=True, host='localhost', port=5000, use_reloader=False)
    else:
        print("\n❌ Impossible de démarrer l'API sans modèle.")
        print("Exécutez d'abord: python train.py")