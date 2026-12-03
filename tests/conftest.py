"""Seleciona explicitamente o pacote do aluno ou o gabarito."""
import os
import sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[1]
PASTA = "solucao" if os.environ.get("PAINELQA_SOLUCAO") == "1" else "src"
sys.path.insert(0, str(RAIZ / PASTA))
