# painelQA — Projeto Atlas

Material da aula **Visualização Avançada de Dados de Qualidade**, da disciplina **Engenharia de Software com IA**.

**Dados sintéticos para fins didáticos.** Nenhuma informação representa um sistema real. Os CSVs começam com esse aviso em uma linha de comentário. As probabilidades são fornecidas pelo cenário, não calculadas por um modelo de IA treinado ou calibrado.

> Cobertura mostra onde testamos. Risco mostra onde ainda precisamos de evidência.

## A atividade

Você vai **especificar, construir e validar um dashboard interativo com assistência de IA**, em nove etapas. O produto é **um único arquivo `dashboard.html`** gerado pela própria IA, com abas Executivo e Técnico, filtros, gráficos interativos e uma aba de autoverificação. **Não há Streamlit, servidor nem instalação obrigatória:** só uma plataforma de IA e um navegador.

1. Abra uma plataforma de IA de sua escolha (com prévia de HTML, se possível).
2. Anexe `docs/especificacao.md` e `data/atlas_dados.json` e siga o [roteiro com prompts prontos](docs/roteiro_ia.md), **um prompt por vez**.
3. A cada etapa, interaja com o resultado, confira os números esperados e salve a versão aprovada.
4. Registre suas verificações em [REGISTRO_IA.md](REGISTRO_IA.md) e escreva a recomendação final em [RESPOSTA.md](RESPOSTA.md).

O que você pratica: requisitos claros, implementação incremental, testes (os 33 casos de `data/casos_teste.json`), revisão crítica do código gerado e comunicação de decisões.

Para um pacote sem o gabarito: `python scripts/empacotar_atividade.py` cria `dist/painelqa-aluno.zip` com dados, especificação, roteiro e instruções.

## Etapas

| # | Etapa | Resultado interativo |
|---|---|---|
| 1 | Entender os dados e criar o esqueleto | Abas navegáveis, dados embutidos e contagens conferidas |
| 2 | Métricas e autoverificação | 33 de 33 casos passando na aba Verificações |
| 3 | Barras de risco | Gráfico ordenado, três cores, tooltip |
| 4 | Dispersão, heatmap, tabela e filtros | Técnico com filtros e estado vazio |
| 5 | KPIs do Executivo | Quatro indicadores com metas e períodos |
| 6 | Histórico e previsão | Tendência com janela futura identificada |
| 7 | Kaplan-Meier | Curvas por versão com censura e IC de 95% |
| 8 | Antipadrões e validação | Errado × corrigido e tabela requisito × evidência |
| 9 | Decisões e entrega | `RESPOSTA.md` e `REGISTRO_IA.md` |

As metas didáticas são taxa de falha ≤ 5%, MTTD ≤ 4 h, MTTR ≤ 12 h e estoque total ≤ 25. Menor é melhor.

## Rubrica de avaliação

| Critério | Peso | Evidência esperada |
|---|---:|---|
| Clareza e adequação do formato | 25% | Gráficos legíveis, eixos, unidades e formato compatível com a pergunta |
| Correção das métricas | 20% | 33 de 33 casos passando, fórmulas corretas e números conferidos |
| Uso de meta, contexto e cor com significado | 20% | Metas explícitas, comparação temporal e paleta consistente |
| Separação entre público executivo e técnico | 15% | Decisão e KPIs no Executivo; investigação e filtros no Técnico |
| Interpretação escrita e recomendação | 20% | Conclusão autoral com números, limitações, ação e revisão crítica da IA |

A avaliação considera sua capacidade de revisar e justificar o software produzido com IA, além do resultado visual.

## Organização

| Caminho | Conteúdo |
|---|---|
| `docs/especificacao.md` | Requisitos do dashboard, dados, contratos das métricas e metas |
| `docs/roteiro_ia.md` | Prompts e critérios de revisão das nove etapas |
| `docs/antipadroes.md` | Comparações visuais e justificativas |
| `data/*.csv` | Cinco conjuntos de dados com separador `;` (fonte) |
| `data/atlas_dados.json` | Os cinco conjuntos consolidados, para anexar ou colar na IA |
| `data/casos_teste.json` | 33 casos de teste das métricas |
| `REGISTRO_IA.md` | Evidências, decisões e correções no trabalho com IA |
| `RESPOSTA.md` | Entrega da recomendação final |

**Material do professor** (não use durante a atividade):

| Caminho | Conteúdo |
|---|---|
| `solucao/dashboard.html` | Dashboard completo de referência |
| `solucao/dashboard.template.html` | Modelo do gabarito, sem dados embutidos |
| `solucao/painelqa/metricas.py` | Referência de cálculo em Python |
| `solucao/RESPOSTA.md` | Exemplo de recomendação |
| `tests/` | Testes Python: contratos, casos de teste e números dos CSVs |
| `scripts/` | Geração de dados, empacotamento e verificação automática |

## Manutenção (professor)

Requer Python **3.11 ou superior**:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python data/gerar_dados.py        # CSVs, semente 42
python scripts/exportar_dados.py  # data/atlas_dados.json
python scripts/montar_gabarito.py # solucao/dashboard.html
python docs/gerar_antipadroes.py  # docs/imagens/*.png
pytest -q
playwright install chromium
python scripts/verificar_dashboard.py solucao/dashboard.html --estrito
```

`verificar_dashboard.py` também aceita o `dashboard.html` de um aluno (sem `--estrito`): falha se houver erro no console e executa os casos de teste em `window.AtlasMetricas`. O workflow `.github/workflows/testes.yml` roda essas verificações em Python 3.11.

Os CSVs usam `sep=";"` e `comment="#"`; decimais usam ponto. Licença [MIT](LICENSE).
