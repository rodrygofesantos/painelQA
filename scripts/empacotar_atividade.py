"""Empacota o material do aluno para uso em uma plataforma de IA."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

RAIZ = Path(__file__).resolve().parents[1]

def empacotar():
    """Inclui somente os arquivos didáticos; exclui gabarito e ambiente local."""
    arquivos = [
        "README.md", "requirements.txt", "LICENSE", "RESPOSTA.md", "REGISTRO_IA.md",
        "docs/roteiro_ia.md", "docs/antipadroes.md", "docs/gerar_antipadroes.py",
        "scripts/empacotar_atividade.py",
    ]
    for pasta, padrao in [
        ("data", "*.csv"), ("data", "*.py"), ("src/painelqa", "*.py"),
        ("app", "*.py"), ("tests", "*.py"), ("notebooks", "*.ipynb"),
        ("docs/imagens", "*.png"),
    ]:
        arquivos.extend(str(p.relative_to(RAIZ)) for p in (RAIZ / pasta).glob(padrao))
    destino = RAIZ / "dist/painelqa-aluno.zip"
    destino.parent.mkdir(exist_ok=True)
    with ZipFile(destino, "w", ZIP_DEFLATED) as pacote:
        for nome in sorted(arquivos):
            pacote.write(RAIZ / nome, arcname=f"painelqa-aluno/{nome}")
    return destino

if __name__ == "__main__":
    print(f"Pacote da atividade criado: {empacotar()}")
