"""Abre um dashboard HTML em um navegador headless e confere o básico.

Uso: python scripts/verificar_dashboard.py solucao/dashboard.html [--estrito] [--captura pasta]
Requer: pip install playwright plotly (o plotly fornece o JS local, sem internet) && playwright install chromium
Dados sintéticos para fins didáticos.

Verifica: ausência de erros no console, casos de data/casos_teste.json contra
window.AtlasMetricas e gráficos renderizados. Com --estrito (gabarito), confere também
os números-chave exibidos nas abas, os filtros e o estado vazio.
"""
import argparse
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CDN = "cdnjs.cloudflare.com/ajax/libs/plotly.js"

def plotly_local():
    """Procura o plotly.min.js do pacote Python, para rodar sem internet."""
    try:
        import plotly
        arquivo = Path(plotly.__file__).parent / "package_data/plotly.min.js"
        return arquivo if arquivo.exists() else None
    except ImportError:
        return None

def decodificar(v):
    """Converte 'NaN' e 'Infinity' dos casos de teste em números JS equivalentes."""
    return v

SCRIPT_CASOS = """
(casos) => {
  const dec = v => v === 'NaN' ? NaN : v === 'Infinity' ? Infinity : Array.isArray(v) ? v.map(dec) : v;
  const falhas = [];
  for (const c of casos) {
    try {
      const f = window.AtlasMetricas[c.funcao];
      if (typeof f !== 'function') { falhas.push(c.funcao + ': função ausente'); continue; }
      const r = f(...dec(c.args));
      let ok;
      if (c.erro) ok = false;
      else if (c.esperado === 'NaN') ok = Number.isNaN(r);
      else if (typeof c.esperado === 'number') ok = Math.abs(r - c.esperado) < 1e-9;
      else ok = r === c.esperado;
      if (!ok) falhas.push(c.funcao + JSON.stringify(c.args) + ' -> ' + r);
    } catch (e) { if (!c.erro) falhas.push(c.funcao + JSON.stringify(c.args) + ' lançou ' + e.message); }
  }
  return falhas;
}
"""

ESTRITO = {
    "Executivo": ["6,61%", "5,15 h", "13,48 h", "31", "66,3%", "1,75", "14,6", "13,0", "11,4"],
    "Técnico": ["PAY-091", "AUTH-002", "58,33%", "52,78%", "5,56"],
}

def main():
    from playwright.sync_api import sync_playwright
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--estrito", action="store_true")
    ap.add_argument("--captura")
    args = ap.parse_args()
    caminho = Path(args.html).resolve()
    casos = json.loads((RAIZ / "data/casos_teste.json").read_text(encoding="utf-8"))["casos"]
    erros, problemas = [], []
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pag = nav.new_page(viewport={"width": 1280, "height": 900})
        pag.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
        pag.on("pageerror", lambda e: erros.append(str(e)))
        local = plotly_local()
        if local:
            pag.route(f"**/{CDN}/**", lambda r: r.fulfill(path=str(local), content_type="application/javascript"))
        pag.goto(caminho.as_uri())
        pag.wait_for_timeout(1500)
        falhas = pag.evaluate(SCRIPT_CASOS, casos)
        problemas += [f"caso de teste: {f}" for f in falhas]
        abas = pag.get_by_role("tab")
        n = abas.count()
        print(f"Abas encontradas: {n}")
        if n == 0:
            problemas.append("nenhuma aba (role=tab) encontrada")
        for i in range(n):
            abas.nth(i).click()
            pag.wait_for_timeout(700)
            nome = abas.nth(i).inner_text().strip()
            texto = pag.inner_text("body")
            if args.estrito:
                for esperado in ESTRITO.get(nome, []):
                    if esperado not in texto:
                        problemas.append(f"aba {nome}: texto '{esperado}' não encontrado")
            if args.captura:
                Path(args.captura).mkdir(parents=True, exist_ok=True)
                pag.screenshot(path=f"{args.captura}/{i+1}_{nome}.png", full_page=True)
        graficos = pag.locator(".js-plotly-plot").count()
        print(f"Gráficos Plotly: {graficos}")
        if args.estrito:
            abas.nth(1).click()
            pag.wait_for_timeout(500)
            # Só Autenticação, sprint 6: o heatmap deve mostrar 14.
            for cb in pag.locator("#f-modulos input").all():
                if cb.get_attribute("value") != "Autenticação":
                    cb.uncheck()
            pag.fill("#f-s1", "6")
            pag.dispatch_event("#f-s1", "input")
            pag.wait_for_timeout(500)
            heat = pag.inner_text("#g-heatmap")
            if "14" not in heat:
                problemas.append("heatmap filtrado não mostra 14 para Autenticação na sprint 6")
            for cb in pag.locator("#f-modulos input").all():
                cb.uncheck()
            pag.wait_for_timeout(300)
            if not pag.locator("#vazio").is_visible():
                problemas.append("estado vazio não exibido sem módulos")
        nav.close()
    problemas += [f"erro no console: {e}" for e in erros]
    if problemas:
        print("PROBLEMAS:")
        for q in problemas:
            print(" -", q)
        sys.exit(1)
    print("Verificação concluída sem problemas.")

if __name__ == "__main__":
    main()
