# Especificação do dashboard — Projeto Atlas

**Disciplina: Engenharia de Software com IA** • Dados sintéticos para fins didáticos.

Este documento é o **requisito** que você entrega à IA. A IA implementa; você verifica. Nada aqui depende de fornecedor de plataforma.

## 1. Produto

Um único arquivo **`dashboard.html`**, autocontido e interativo, em português brasileiro:

- HTML + CSS + JavaScript; os dados de `data/atlas_dados.json` ficam embutidos no arquivo como `const DADOS = {...}`. Não é permitido ler os CSVs por `fetch` nem depender de servidor.
- Biblioteca de gráficos carregada por CDN (sugestão: Plotly.js em `cdnjs.cloudflare.com`). Se a prévia da plataforma bloquear scripts externos, peça outra biblioteca permitida ou SVG/JavaScript puro.
- Gráficos com dica ao passar o mouse (tooltip), título, eixos com unidade e legenda quando houver mais de uma cor.
- Quatro abas: **Executivo**, **Técnico**, **Antipadrões** e **Verificações**.
- Sem Streamlit, sem backend, sem treinar modelo: `prob_defeito` é uma entrada sintética do cenário.

## 2. Dados

Os cinco conjuntos estão em `data/*.csv` (separador `;`, linha de comentário `#` inicial) e, já consolidados, em `data/atlas_dados.json` (valores ausentes = `null`).

- **modulos:** `module_id, modulo, loc, cobertura, prob_defeito, defeitos`. São 14 componentes vinculados a Autenticação (AUTH), Pagamentos (PAY), Pedidos (ORD) e Relatórios (REP): quatro referências e dez submódulos. LOC é a quantidade de linhas de código; cobertura e probabilidade são proporções de 0 a 1. Defeitos são contagens do retrato de cada componente. PAY-091: probabilidade 0,75 e cobertura 0,60; ORD-114: 0,55 e 0,70; REP-045: 0,25 e 0,45; AUTH-002: 0,65 e 0,55.
- **defeitos_sprint:** `modulo, sprint, defeitos_abertos`. Estoques ao fim das sprints 1–6. **Não some estoques entre sprints:** o mesmo defeito pode persistir.
- **historico_defeitos:** `periodo, defeitos`, períodos 1–5. Série didática independente dos estoques por sprint; 6–8 são períodos futuros.
- **incidentes:** `versao, semana, falhou`. Cada linha é uma unidade acompanhada até a primeira falha ou censura. 36 observações por versão. `falhou=1` é evento; `0` é censura administrativa na semana 16, **não** uma falha. Não há módulo nem sprint neste conjunto.
- **execucoes_teste:** `data, modulo, total, falhas, mttd_h, mttr_h`. 42 dias a partir de 05/01/2026, quatro módulos por dia; `total` é o número de execuções. Cada falha é um evento detectado e reparado; os tempos são médias das falhas daquela linha, em horas. Sem falhas, os tempos são `null` (não zero).

Os conjuntos têm granularidades distintas. Não junte componentes e execuções apenas pelo módulo sem agregar antes, pois isso multiplicaria contagens. Cobertura é um retrato estático: não invente tendência histórica para ela.

## 3. Métricas (contratos)

As funções recebem números. Valores negativos ou não finitos são inválidos e **lançam erro** (`throw new Error(...)`), exceto tempo ausente em linhas sem eventos (peso 0), que é ignorado.

| Função | Contrato |
|---|---|
| `densidadeDefeitos(defeitos, loc)` | `1000 * defeitos / loc`, defeitos/KLOC; `loc > 0` |
| `taxaFalha(falhas, total)` | `falhas / total`, proporção; `total > 0` e `0 ≤ falhas ≤ total` |
| `mediaTempos(tempos, pesos)` | `soma(tempo * peso) / soma(peso)`; listas de mesmo tamanho; pesos não negativos; ignore peso zero; sem eventos retorne `NaN` |
| `mttd(tempos, pesos)` | Média ponderada do tempo de detecção, em horas; pesos são quantidades de falhas |
| `mttr(tempos, pesos)` | Média ponderada do tempo de reparo, em horas; mesmos critérios |
| `nivelRisco(p)` | `"baixo"`: `[0; 0,30)`; `"médio"`: `[0,30; 0,60)`; `"alto"`: `[0,60; 1]`; fora de `[0; 1]` é inválido |

**Obrigatório:** exponha as seis funções em `window.AtlasMetricas`. Assim a aba Verificações (e o script opcional do professor) executam os casos de `data/casos_teste.json` contra o seu código.

Taxa agregada = soma de falhas ÷ soma de execuções (nunca média simples de percentuais). Densidade agregada = soma de defeitos ÷ soma de LOC. Cobertura agregada é ponderada por LOC. Faixas de risco e metas são escolhas didáticas, não padrões universais. Baixa cobertura no quadrante significa **menos de 60%**: PAY-091 fica na fronteira; AUTH-002 fica dentro.

## 4. Aba Executivo (global; os filtros não a afetam)

1. **Decisão** em destaque, com números.
2. **Quatro KPIs**, cada um com valor, unidade, meta, diferença e período: taxa de falha (meta ≤ 5%), MTTD (≤ 4 h), MTTR (≤ 12 h) e defeitos abertos (≤ 25). Menor é melhor. Os três primeiros comparam os **últimos sete dias** de `execucoes_teste` com os **sete anteriores**; a diferença da taxa é em pontos percentuais. O estoque compara as sprints 6 e 5. Uma tendência favorável não garante que a meta foi atingida.
3. **Contexto estático:** cobertura ponderada por LOC e densidade de defeitos, sem inventar tendência.
4. **Tendência:** histórico dos períodos 1–5 e previsão dos períodos 6–8 por regressão linear simples; previsão em outra cor e tracejada, janela futura sombreada, texto dizendo que a sombra **não** é intervalo de confiança e que cinco observações geram grande incerteza.

## 5. Aba Técnico

1. **Barras horizontais** dos componentes ordenadas por `prob_defeito`, eixo de 0 a 1, três cores de risco com legenda.
2. **Dispersão** `prob_defeito` (x) × `cobertura` (y), ambos de 0 a 1, no máximo três cores; destaque ao quadrante `p ≥ 0,60` e `cobertura < 0,60`.
3. **Heatmap** de defeitos abertos por módulo e sprint.
4. **Tabela** ordenável dos componentes.
5. **Filtros:** módulos (múltipla escolha) filtram barras, dispersão, tabela e heatmap; o intervalo de sprints filtra **somente** o heatmap. Explique isso na interface. Seleção vazia mostra mensagem, sem erro. Botão para restaurar.
6. **Kaplan-Meier** das duas versões, com marcas de censura e intervalos de confiança de 95%. É global: não responde aos filtros. Mostre S(16) e a diferença em pontos percentuais, sem alegar melhoria causal ou significância estatística.

## 6. Aba Antipadrões

Seletor com três cenários (eixo truncado, cores sem significado, volume sem denominador). Para cada um, mostre lado a lado uma versão rotulada **ERRADO** e outra **CORRIGIDO**, e uma explicação do efeito sobre a decisão. Estes gráficos ficam separados do painel real.

## 7. Aba Verificações

Mostra (a) as contagens dos conjuntos e (b) o resultado de cada caso de `data/casos_teste.json` com função, argumentos, esperado, obtido e estado passou/falhou. Os casos ficam embutidos no HTML como `const CASOS = {...}`.

## 8. Qualidade esperada

Texto e rótulos em português; unidades em todos os eixos e KPIs; cor com significado (vermelho/âmbar/azul-petróleo para risco, não decorativa); contraste legível; sem erros no console do navegador; layout utilizável em tela estreita.
