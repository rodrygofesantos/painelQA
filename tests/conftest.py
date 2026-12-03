"""Os testes validam o gabarito Python, que é a referência de cálculo do professor."""
import sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "solucao"))
