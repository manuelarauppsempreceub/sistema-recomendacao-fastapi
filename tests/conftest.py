import sys
from pathlib import Path

# Garante que a raiz do projeto (onde está a pasta "app") esteja no sys.path
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
