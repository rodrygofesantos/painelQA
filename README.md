# painelQA — Projeto Atlas

Material da aula **Visualização Avançada de Dados de Qualidade**, da disciplina **Engenharia de Software com IA**.

**Dados sintéticos para fins didáticos.** Nenhuma informação representa um sistema real. Os CSVs começam com esse aviso em uma linha de comentário. As probabilidades são fornecidas pelo cenário, não calculadas por um modelo de IA treinado ou calibrado.

> Cobertura mostra onde testamos. Risco mostra onde ainda precisamos de evidência.

## Comece pela atividade com IA

O objetivo é **especificar, construir e validar dashboards com assistência de IA**, em etapas. Você pratica requisitos, implementação incremental, testes, revisão de código e comunicação de decisões na Engenharia de Software com IA.

1. Abra uma plataforma de IA de sua escolha e importe o repositório ou anexe os arquivos da atividade.
2. Siga o [roteiro com prompts prontos](docs/roteiro_ia.md), começando pelo diagnóstico das capacidades do ambiente.
3. Construa as abas Técnico e Executivo por incrementos, conferindo os dados e executando os testes a cada etapa relevante.
4. Registre suas verificações em [REGISTRO_IA.md](REGISTRO_IA.md) e escreva a recomendação final em [RESPOSTA.md](RESPOSTA.md).

Para executar inteiramente na plataforma, é necessário suporte a Python, instalação de dependências, terminal e prévia Streamlit. Se ela só gerar código, execute-o em um ambiente Python externo com os comandos abaixo. O roteiro explica os dois caminhos sem depender de fornecedor. O notebook é um apoio opcional ao percurso com IA.

Para preparar um pacote sem o gabarito: `python scripts/empacotar_atividade.py`. O arquivo `dist/painelqa-aluno.zip` contém dados, esqueleto, testes, notebook e instruções.

## Preparação e execução em ambiente Python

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
| `docs/roteiro_ia.md` | Prompts e critérios de revisão das nove etapas |
| `REGISTRO_IA.md` | Evidências, decisões e correções no trabalho com IA |
| `scripts/empacotar_atividade.py` | Pacote para anexar à plataforma, sem gabarito |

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

Use os prompts completos e os critérios de revisão em [docs/roteiro_ia.md](docs/roteiro_ia.md). Envie **um prompt por vez** e valide a entrega antes de avançar.

1. **Preparar o ambiente e entender os dados:** Tabela dos cinco arquivos, diagnóstico do ambiente e saída real do teste inicial.
2. **Construir e verificar as métricas:** Métricas implementadas, explicação das fórmulas e 26 testes passando no pacote do aluno.
3. **Criar o primeiro gráfico e a aba Técnico:** Primeira versão executável do dashboard com barras e heatmap.
4. **Adicionar dispersão, heatmap e filtros:** Dashboard técnico com três gráficos, tabela e filtros funcionando.
5. **Construir a aba Executivo:** Dashboard executivo com quatro indicadores, metas, tendências e recomendação.
6. **Separar histórico e previsão:** Gráfico de tendência integrado ao Executivo com previsão identificada.
7. **Comparar versões com Kaplan-Meier:** Curvas integradas ao Técnico e interpretação da censura e da incerteza.
8. **Revisar um antipadrão e validar o produto:** Comparação errado/certo, código final e registro dos testes realizados.
9. **Explicar decisões e entregar:** RESPOSTA.md escrito pelo aluno, REGISTRO_IA.md e dashboard reproduzível.

As metas sugeridas no gabarito são taxa de falha ≤ 5%, MTTD ≤ 4 h, MTTR ≤ 12 h e estoque total ≤ 25. Os três primeiros indicadores comparam os últimos sete dias com os sete anteriores; o estoque compara sprints 6 e 5. Menor é melhor. Uma tendência favorável não garante que a meta foi atingida.

## Rubrica de avaliação

| Critério | Peso | Evidência esperada |
|---|---:|---|
| Clareza e adequação do formato | 25% | Gráficos legíveis, eixos, unidades e formato compatível com a pergunta |
| Correção das métricas | 20% | Testes do aluno passando, fórmulas corretas e saídas reais registradas |
| Uso de meta, contexto e cor com significado | 20% | Metas explícitas, comparação temporal e paleta consistente |
| Separação entre público executivo e técnico | 15% | Decisão e KPIs no Executivo; investigação e filtros no Técnico |
| Interpretação escrita e recomendação | 20% | Conclusão autoral com números, limitações, ação e revisão crítica da IA |

Entregue os arquivos implementados, evidências dos dashboards e filtros, a comparação errado/certo, a saída real dos testes, `REGISTRO_IA.md` e `RESPOSTA.md`. O notebook com interpretações pode reunir as evidências, mas é opcional no percurso direto pela plataforma. A avaliação considera sua capacidade de revisar e justificar o software produzido com IA, além do resultado visual.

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
