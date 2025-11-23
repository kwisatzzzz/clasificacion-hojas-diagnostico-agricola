import os

def crear_estructura_proyecto():
    """
    Script para crear automáticamente toda la estructura del proyecto
    de clasificación de hojas para diagnóstico agrícola
    """
    
    # Nombre de la carpeta raíz del proyecto
    # Usa "." para crear todo en la carpeta actual (proyecto_hojas)
    proyecto = "."
    
    # Lista de todas las carpetas a crear
    carpetas = [
        # Data
        "data/raw",
        "data/processed/train",
        "data/processed/validation",
        "data/processed/test",
        "data/augmented",
        
        # Notebooks
        "notebooks",
        
        # Source code
        "src/data",
        "src/models",
        "src/utils",
        "src/agent",
        
        # Models
        "models/trained",
        "models/checkpoints",
        
        # Results
        "results/plots",
        "results/reports",
        "results/predictions",
        
        # Tests
        "tests",
        
        # App
        "app/assets",
        
        # Docs
        "docs"
    ]
    
    # Lista de archivos a crear (vacíos inicialmente)
    archivos = {
        # Archivos raíz
        "README.md": "# Clasificación del Estado de las Hojas para Diagnóstico Agrícola\n\n## Proyecto de IA - Visión por Computadora\n",
        "requirements.txt": "tensorflow==2.15.0\nopencv-python==4.8.1.78\nscikit-learn==1.3.2\nnumpy==1.24.3\npandas==2.1.3\nmatplotlib==3.8.2\nseaborn==0.13.0\nPillow==10.1.0\ntqdm==4.66.1\npyyaml==6.0.1\nstreamlit==1.29.0\njupyter==1.0.0\n",
        ".gitignore": "# Python\n__pycache__/\n*.py[cod]\n*$py.class\n*.so\n.Python\n\n# Jupyter\n.ipynb_checkpoints\n\n# Data\ndata/raw/\ndata/augmented/\n\n# Models\nmodels/trained/*.h5\nmodels/trained/*.keras\nmodels/checkpoints/\n\n# Results\nresults/\n\n# Environment\n.env\nvenv/\nENV/\n\n# IDEs\n.vscode/\n.idea/\n",
        "config.yaml": """# Configuración del proyecto
data:
  raw_path: "data/raw/"
  processed_path: "data/processed/"
  image_size: [224, 224]
  batch_size: 32
  validation_split: 0.2
  test_split: 0.1

model:
  input_shape: [224, 224, 3]
  num_classes: null  # Se define según el dataset
  learning_rate: 0.001
  epochs: 50
  optimizer: "adam"

training:
  early_stopping_patience: 10
  reduce_lr_patience: 5
  checkpoint_path: "models/checkpoints/"
  save_best_only: true

preprocessing:
  normalize: true
  augmentation: true
  augmentation_params:
    rotation_range: 20
    width_shift_range: 0.2
    height_shift_range: 0.2
    horizontal_flip: true
    zoom_range: 0.2
""",
        
        # Notebooks
        "notebooks/01_exploracion_datos.ipynb": "",
        "notebooks/02_preprocesamiento.ipynb": "",
        "notebooks/03_entrenamiento_modelo.ipynb": "",
        "notebooks/04_evaluacion_resultados.ipynb": "",
        
        # Source - Init files
        "src/__init__.py": "",
        "src/data/__init__.py": "",
        "src/models/__init__.py": "",
        "src/utils/__init__.py": "",
        "src/agent/__init__.py": "",
        
        # Source - Data
        "src/data/data_loader.py": '"""\nMódulo para cargar el dataset de imágenes\n"""\n\nimport os\nimport cv2\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\n\n# TODO: Implementar funciones de carga de datos\n',
        "src/data/preprocessing.py": '"""\nMódulo para preprocesamiento de imágenes\n"""\n\nimport cv2\nimport numpy as np\n\n# TODO: Implementar funciones de preprocesamiento\n',
        "src/data/augmentation.py": '"""\nMódulo para aumento de datos (data augmentation)\n"""\n\nimport cv2\nimport numpy as np\nfrom tensorflow.keras.preprocessing.image import ImageDataGenerator\n\n# TODO: Implementar funciones de augmentation\n',
        
        # Source - Models
        "src/models/cnn_architecture.py": '"""\nDefinición de la arquitectura de la CNN\n"""\n\nfrom tensorflow import keras\nfrom tensorflow.keras import layers\n\n# TODO: Implementar arquitectura CNN\n',
        "src/models/train.py": '"""\nLógica de entrenamiento del modelo\n"""\n\nimport tensorflow as tf\n\n# TODO: Implementar entrenamiento\n',
        "src/models/evaluate.py": '"""\nEvaluación del modelo\n"""\n\nimport numpy as np\nfrom sklearn.metrics import classification_report, confusion_matrix\n\n# TODO: Implementar evaluación\n',
        
        # Source - Utils
        "src/utils/visualization.py": '"""\nUtilidades para visualización\n"""\n\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\n# TODO: Implementar funciones de visualización\n',
        "src/utils/metrics.py": '"""\nCálculo de métricas de evaluación\n"""\n\nfrom sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score\n\n# TODO: Implementar cálculo de métricas\n',
        "src/utils/config.py": '"""\nGestión de configuración desde config.yaml\n"""\n\nimport yaml\n\ndef load_config(config_path="config.yaml"):\n    with open(config_path, "r") as f:\n        return yaml.safe_load(f)\n',
        
        # Source - Agent
        "src/agent/diagnostic_agent.py": '"""\nAgente de diagnóstico de enfermedades en hojas\n"""\n\nimport tensorflow as tf\nimport cv2\nimport numpy as np\n\n# TODO: Implementar agente de diagnóstico\n',
        "src/agent/recommendations.py": '"""\nSistema de recomendaciones según enfermedad detectada\n"""\n\n# TODO: Implementar sistema de recomendaciones\n',
        
        # Tests
        "tests/__init__.py": "",
        "tests/test_preprocessing.py": '"""\nTests para preprocesamiento\n"""\n\nimport pytest\n\n# TODO: Implementar tests\n',
        "tests/test_model.py": '"""\nTests para el modelo\n"""\n\nimport pytest\n\n# TODO: Implementar tests\n',
        "tests/test_agent.py": '"""\nTests para el agente\n"""\n\nimport pytest\n\n# TODO: Implementar tests\n',
        
        # App
        "app/streamlit_app.py": '"""\nInterfaz web con Streamlit para diagnóstico de hojas\n"""\n\nimport streamlit as st\nimport cv2\nimport numpy as np\nfrom PIL import Image\n\n# TODO: Implementar interfaz Streamlit\n',
        
        # Docs
        "docs/manual_usuario.md": "# Manual de Usuario\n\n## Instrucciones de uso del sistema\n\n(Por completar)\n",
    }
    
    print("🚀 Creando estructura del proyecto...\n")
    
    # Crear carpeta raíz (si proyecto != "." la crea, sino usa la actual)
    if proyecto != "." and not os.path.exists(proyecto):
        os.makedirs(proyecto)
        print(f"✅ Carpeta raíz creada: {proyecto}/")
    
    # Crear todas las carpetas
    for carpeta in carpetas:
        ruta = os.path.join(proyecto, carpeta)
        if not os.path.exists(ruta):
            os.makedirs(ruta)
            print(f"📁 Carpeta creada: {carpeta}/")
    
    print("\n📄 Creando archivos...\n")
    
    # Crear todos los archivos
    for archivo, contenido in archivos.items():
        ruta = os.path.join(proyecto, archivo)
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        print(f"✅ Archivo creado: {archivo}")
    
    print(f"\n🎉 ¡Estructura del proyecto creada exitosamente!")
    print(f"\n📂 Todo se creó en la carpeta actual: proyecto_hojas/")
    print(f"\n💡 Próximos pasos:")
    print(f"   1. python -m venv venv")
    print(f"   2. venv\\Scripts\\activate  (Windows) o source venv/bin/activate (Mac/Linux)")
    print(f"   3. pip install -r requirements.txt")
    print(f"   4. ¡Comienza a trabajar! 🚀")

if __name__ == "__main__":
    crear_estructura_proyecto()