# painelQA — Projeto Atlas

Material da aula **Visualização Avançada de Dados de Qualidade**, da pós-graduação em Engenharia de Qualidade com IA e Análise de Dados.

**Dados sintéticos para fins didáticos.** Nenhuma informação representa um sistema real. Os CSVs começam com esse aviso em uma linha de comentário. As probabilidades são fornecidas pelo cenário, não calculadas por um modelo de IA treinado ou calibrado.

> Cobertura mostra onde testamos. Risco mostra onde ainda precisamos de evidência.

## Preparação e execução

Requer Python **3.11 ou superior**. Execute os comandos na raiz do repositório:

```bash
git clone https://github.com/rodrygofesantos/painelQA.git
cd painelQA
python -m venv .venv
source .venv/bin/activate
# No Windows (PowerShell): .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python data/gerar_dados.py
jupyter notebook
```

Abra `notebooks/00_exemplo_resolvido.ipynb` e depois `notebooks/01_atividade.ipynb`. Selecione o kernel do ambiente instalado. O notebook de atividade executa sem erro inicialmente porque contém células TODO que ainda não chamam as funções incompletas. Reinicie o kernel após editar os arquivos Python.

```bash
streamlit run app/dashboard.py
pytest -q
```

**Os testes do aluno devem falhar inicialmente**, com `NotImplementedError`. Implemente as métricas até todos passarem. O dashboard inicial apresenta o heatmap e orientações para completar as abas.

Para consultar e executar o gabarito sem substituir o trabalho do aluno:

```bash
# macOS / Linux
PAINELQA_SOLUCAO=1 pytest -q
# PowerShell:
# $env:PAINELQA_SOLUCAO="1"; pytest -q
# Remove-Item Env:PAINELQA_SOLUCAO
streamlit run solucao/dashboard.py
```

Abra `solucao/01_atividade_resolvida.ipynb` em um **kernel novo**. A variável `PAINELQA_SOLUCAO` seleciona o pacote apenas nos testes; não muda o notebook ou o dashboard. O workflow `.github/workflows/testes.yml` testa o gabarito em Python 3.11.

## Organização

| Caminho | Conteúdo |
|---|---|
| `data/gerar_dados.py` | Gerador reproduzível, semente 42 |
| `data/*.csv` | Cinco conjuntos de dados com separador `;` |
| `notebooks/00_exemplo_resolvido.ipynb` | Heatmap explicado passo a passo |
| `notebooks/01_atividade.ipynb` | Nove etapas e respostas para completar |
| `src/painelqa/metricas.py` | Contratos dos KPIs e TODOs |
| `src/painelqa/graficos.py` | Heatmap pronto; demais gráficos com TODOs |
| `app/dashboard.py` | Esqueleto Executivo / Técnico |
| `solucao/painelqa/` | Implementações completas de métricas e gráficos |
| `solucao/dashboard.py` | Dashboard completo |
| `solucao/01_atividade_resolvida.ipynb` | Gabarito com interpretações |
| `tests/test_metricas.py` | Fórmulas, limites e entradas inválidas |
| `docs/antipadroes.md` | Comparações visuais e justificativas |
| `RESPOSTA.md` | Entrega da recomendação final |

## Dados e unidades

Todos os dados são sintéticos para fins didáticos. Leia os CSVs com `pd.read_csv(caminho, sep=";", comment="#")`; decimais usam ponto. Cada execução do gerador sobrescreve os cinco CSVs de forma reproduzível.

- **modulos.csv:** `module_id;modulo;loc;cobertura;prob_defeito;defeitos`. São 14 componentes vinculados a Autenticação (AUTH), Pagamentos (PAY), Pedidos (ORD) e Relatórios (REP): quatro referências e dez submódulos. LOC é a quantidade de linhas de código; cobertura e probabilidade são proporções de 0 a 1. Defeitos são contagens do retrato de cada componente. PAY-091: probabilidade 0,75 e cobertura 0,60; ORD-114: 0,55 e 0,70; REP-045: 0,25 e 0,45; AUTH-002: 0,65 e 0,55.
- **defeitos_sprint.csv:** `modulo;sprint;defeitos_abertos`. Estoques ao fim das sprints 1–6: Autenticação 3, 5, 8, 9, 12, 14; Pagamentos 2, 4, 4, 7, 9, 10; Pedidos 1, 1, 2, 3, 3, 4; Relatórios 1, 2, 1, 2, 3, 3. Não some estoques entre sprints: o mesmo defeito pode persistir.
- **historico_defeitos.csv:** `periodo;defeitos`, valores 22, 19, 24, 17, 15 nos períodos 1–5. É uma série didática independente dos estoques por sprint; 6–8 são períodos futuros.
- **incidentes.csv:** `versao;semana;falhou`. Cada linha representa uma unidade acompanhada até sua primeira falha ou censura. Há 36 observações por versão. `falhou=1` indica evento; `0` indica censura administrativa na semana 16, não uma falha. A atual tem 15 falhas e termina em 58,33%; a anterior tem 17 e termina em 52,78%, diferença de 5,56 pontos percentuais. Essa construção ilustra Kaplan-Meier e não constitui evidência causal.
- **execucoes_teste.csv:** `data;modulo;total;falhas;mttd_h;mttr_h`. São 42 dias fixos a partir de 05/01/2026, quatro módulos por dia; `total` é o número de execuções. Neste cenário cada falha corresponde a um evento detectado e reparado, e os tempos são médias das falhas daquela linha, em horas. Sem falhas, os tempos ficam vazios. Fora desse cenário, falha de teste não equivale necessariamente a incidente.

Os conjuntos têm granularidades distintas. Não junte componentes e execuções apenas pelo módulo sem agregar antes, pois isso multiplicaria contagens. Cobertura é um retrato estático: não invente sua tendência histórica.

## Contratos das métricas

As funções recebem valores numéricos. Valores negativos ou não finitos são inválidos e devem gerar `ValueError`, exceto tempo faltante em linhas sem eventos, que deve ser ignorado.

| Função | Contrato |
|---|---|
| `densidade_defeitos(defeitos, loc)` | `1000 * defeitos / loc`, defeitos/KLOC; `loc > 0` |
| `taxa_falha(falhas, total)` | `falhas / total`, proporção; `total > 0` e `0 ≤ falhas ≤ total` |
| `media_tempos(tempos, pesos)` | `soma(tempo * peso) / soma(peso)`; listas de mesmo tamanho; pesos não negativos; ignore peso zero; sem eventos retorne `NaN` |
| `mttd(tempos, pesos)` | Média ponderada do tempo de detecção em horas; pesos são quantidades de falhas |
| `mttr(tempos, pesos)` | Média ponderada do tempo de reparo em horas; mesmos critérios |
| `nivel_risco(probabilidade)` | Baixo: `[0; 0,30)`; médio: `[0,30; 0,60)`; alto: `[0,60; 1]`; fora de `[0; 1]` é inválido |

Taxa agregada usa soma de falhas dividida pela soma de execuções. Densidade agregada usa soma de defeitos sobre soma de LOC. Cobertura agregada é ponderada por LOC, assumindo que todas as linhas do cenário sejam elegíveis à cobertura. As faixas de risco e metas são escolhas didáticas, não padrões universais. A baixa cobertura do quadrante significa **menos de 60%**: PAY-091 fica na fronteira, enquanto AUTH-002 fica dentro.

## Roteiro da atividade

1. **Do dado bruto ao painel:** carregue `modulos.csv` e crie barras horizontais ordenadas pela probabilidade de defeito, com cores de risco.
2. **KPIs:** implemente as funções de `src/painelqa/metricas.py` até `pytest` passar. Considere unidades, denominadores e entradas inválidas.
3. **Dispersão multidimensional:** probabilidade prevista no eixo x, cobertura no eixo y, no máximo três cores de risco; destaque o quadrante de alto risco e baixa cobertura.
4. **Heatmap:** reproduza o exemplo resolvido; escreva onde o risco está concentrado e como evolui. Distinga estoque de defeitos de probabilidade prevista.
5. **Tendência e previsão:** use regressão linear ou média móvel para prever 6–8; diferencie a previsão por cor e sombreie a janela futura. Escreva uma frase sobre incerteza. Sombrear o futuro não cria um intervalo de confiança.
6. **Kaplan-Meier:** compare as duas versões com `lifelines`; interprete sobrevivência e censura em semanas. Discuta a incerteza; curvas diferentes não bastam para afirmar melhoria estatística.
7. **Antipadrão:** crie um gráfico errado (eixo truncado, arco-íris ou métrica de vaidade) e uma versão corrigida; justifique a correção. Veja [os exemplos](docs/antipadroes.md).
8. **Dashboard:** complete `app/dashboard.py`. Executivo: 3–4 KPIs com metas e tendências, períodos de comparação e recomendação. Técnico: heatmap, dispersão e filtros por módulo e sprint, permitindo drill-down. Trate seleção vazia e explique quais gráficos cada filtro afeta.
9. **Storytelling:** escreva em `RESPOSTA.md` um parágrafo respondendo: **“Onde ainda precisamos de evidência, e qual decisão você recomenda?”** Inclua evidências numéricas, meta, limitação e próxima ação.

As metas sugeridas no gabarito são taxa de falha ≤ 5%, MTTD ≤ 4 h, MTTR ≤ 12 h e estoque total ≤ 25. Os três primeiros indicadores comparam os últimos sete dias com os sete anteriores; o estoque compara sprints 6 e 5. Menor é melhor. Uma tendência favorável não garante que a meta foi atingida.

## Rubrica de avaliação

| Critério | Peso | Evidência esperada |
|---|---:|---|
| Clareza e adequação do formato | 25% | Gráficos legíveis, eixos, unidades e formato compatível com a pergunta |
| Correção das métricas | 20% | Testes passando, fórmulas e agregações corretas |
| Uso de meta, contexto e cor com significado | 20% | Metas explícitas, comparação temporal e paleta consistente |
| Separação entre público executivo e técnico | 15% | Decisão e KPIs no Executivo; investigação e filtros no Técnico |
| Interpretação escrita e recomendação | 20% | Conclusão sustentada em números, limitações e ação proposta |

Entregue os arquivos implementados, o notebook com gráficos e interpretações, a comparação errado/certo e `RESPOSTA.md`.

## Reprodução e validação

```bash
python data/gerar_dados.py
python docs/gerar_antipadroes.py
jupyter nbconvert --to notebook --execute notebooks/00_exemplo_resolvido.ipynb --output-dir /tmp/painelqa
jupyter nbconvert --to notebook --execute notebooks/01_atividade.ipynb --output-dir /tmp/painelqa
jupyter nbconvert --to notebook --execute solucao/01_atividade_resolvida.ipynb --output-dir /tmp/painelqa
PAINELQA_SOLUCAO=1 pytest -q
```

No Windows, escolha uma pasta temporária local para `--output-dir`. O notebook do aluno continuará sem gráficos até a implementação dos TODOs. O gabarito e o exemplo resolvido executam os gráficos completos. As imagens de antipadrões são geradas por `docs/gerar_antipadroes.py` e versionadas em `docs/imagens/`.

Licença [MIT](LICENSE).
