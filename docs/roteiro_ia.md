# Construindo dashboards interativos com IA, passo a passo

**Disciplina: Engenharia de Software com IA**
Aula: Visualização Avançada de Dados de Qualidade
**Dados sintéticos para fins didáticos.**

Você é responsável por **especificar, revisar, testar e explicar** um software construído com IA. A IA escreve o código; você verifica se atende aos requisitos. O produto é um único arquivo **`dashboard.html`** interativo, construído em **nove etapas**. Não há Streamlit nem instalação obrigatória: basta uma plataforma de IA e um navegador.

## 1. Escolha o seu caminho

| Se a plataforma… | Faça |
|---|---|
| **Mostra prévia de HTML** (artefatos, canvas, "preview", publicar página) | Peça o dashboard e interaja com ele ali mesmo. Salve cada versão aprovada em um arquivo. |
| **Só gera código no chat** | Copie o bloco HTML para `dashboard.html`, abra o arquivo no navegador (duplo clique) e teste. Devolva à IA o que encontrar. |
| **Roda Python/terminal** (opcional) | Além do navegador, você pode validar com `python scripts/verificar_dashboard.py dashboard.html` (veja a seção 4). |

Em qualquer caminho, **a execução real acontece no navegador**: a IA não vê o que você vê, a menos que você descreva ou cole o erro. Gráficos usam uma biblioteca por CDN (sugestão: Plotly.js). Se a prévia bloquear scripts externos ou você estiver sem internet, peça à IA uma alternativa permitida (outra biblioteca ou SVG/JavaScript puro).

## 2. Levar o material para a plataforma

Anexe ou cole, nesta ordem de prioridade:

1. `docs/especificacao.md` — o requisito (obrigatório).
2. `data/atlas_dados.json` — os cinco conjuntos consolidados, ~22 KB (obrigatório).
3. `data/casos_teste.json` — 33 casos das métricas (a partir da etapa 2).
4. `docs/antipadroes.md` — apoio à etapa 8.

Se não houver anexos, cole o conteúdo de cada arquivo em mensagens separadas, avisando o nome do arquivo. Para baixar tudo: repositório `https://github.com/rodrygofesantos/painelQA` (**Code → Download ZIP**) ou, para o pacote só do aluno, `python scripts/empacotar_atividade.py` e use `dist/painelqa-aluno.zip`. A pasta `solucao/` é para a discussão posterior com o professor; **não a use durante a atividade.**

## 3. Prompt de contexto — cole uma vez

```text
Estou na disciplina Engenharia de Software com IA. Vamos construir, em etapas,
um dashboard interativo de qualidade do Projeto Atlas como UM ÚNICO arquivo
dashboard.html (HTML, CSS e JavaScript), sem Streamlit e sem backend.
Todos os dados são sintéticos para fins didáticos. Leia docs/especificacao.md
e data/atlas_dados.json antes de sugerir qualquer coisa. Embuta os dados no
HTML como const DADOS = {...}; não use fetch nem servidor. Não invente dados,
não treine modelo (prob_defeito é entrada do cenário) e não altere os casos
de teste para fazer o código passar. Todo texto e rótulo em português brasileiro.
Trabalhe somente na etapa que eu pedir. Antes de implementar, diga em poucas
linhas o que vai mudar e o resultado esperado. Depois entregue o dashboard.html
COMPLETO e atualizado (não trechos), preservando o que já foi aprovado, explique
as escolhas e diga o que você realmente verificou e o que não conseguiu verificar.
Não afirme que algo funciona sem tê-lo executado. Aguarde minha revisão para avançar.
```

## 4. Ciclo de trabalho em cada etapa

1. Cole o prompt da etapa.
2. Abra o resultado (prévia ou navegador). **Interaja:** passe o mouse, clique, filtre. Abra o console do navegador (F12) e veja se há erros.
3. Compare com a **Sua revisão** da etapa. Peça correções específicas e repita.
4. Salve o arquivo aprovado: `dashboard_v1.html`, `dashboard_v2.html`… (a última aprovada vira `dashboard.html`).
5. Registre em `REGISTRO_IA.md`: o pedido, o que mudou, a evidência e sua decisão.

Distinga sempre **executado e aprovado**, **executado e falhou** e **não executado**. Uma imagem bonita ou a afirmação da IA não substitui verificação.

*Opcional, com Python:* `pip install -r requirements.txt && playwright install chromium` e depois `python scripts/verificar_dashboard.py dashboard.html`. O script abre o HTML, falha se houver erro no console e executa os casos de teste em `window.AtlasMetricas`.

## Etapa 1 — Entender os dados e criar o esqueleto

```text
Etapa 1. Sem usar solucao/, leia docs/especificacao.md e data/atlas_dados.json.
Primeiro, faça um diagnóstico: informe se este ambiente consegue exibir uma
prévia de HTML interativo e executar código, e o que você realmente verificou.
Depois apresente uma tabela dos cinco conjuntos (linhas, colunas, unidades,
granularidade e valores ausentes). Por fim, entregue dashboard.html com o
esqueleto: cabeçalho com o aviso de dados sintéticos, quatro abas funcionais
(Executivo, Técnico, Antipadrões, Verificações), const DADOS embutido e, na aba
Verificações, a contagem de linhas de cada conjunto com "passou/falhou" contra
o esperado. Ainda não implemente métricas nem gráficos.
```

**Resultado esperado:** diagnóstico honesto do ambiente, tabela dos cinco arquivos e um HTML navegável com abas.

**Sua revisão:** 14 componentes, 24 registros de sprint, 5 períodos, 72 observações de sobrevivência e 168 execuções. Tempos vazios sem falhas devem ficar `null`, não zero. As quatro abas trocam de conteúdo ao clicar.

## Etapa 2 — Métricas e autoverificação

```text
Etapa 2. Implemente em JavaScript as seis métricas da seção 3 da especificação
(densidadeDefeitos, taxaFalha, mediaTempos, mttd, mttr, nivelRisco) e exponha-as
em window.AtlasMetricas. Entradas inválidas devem lançar Error. Explique as
fórmulas: densidade por KLOC, taxa agregada, média de tempos ponderada pelas
falhas e os limites das classes de risco. Embuta data/casos_teste.json como
const CASOS e faça a aba Verificações executar todos os casos, mostrando função,
argumentos, esperado, obtido e passou/falhou, com o resumo "N de 33 passaram".
Mostre o resultado real. Se algum caso falhar, corrija o código, nunca o caso.
```

**Resultado esperado:** métricas implementadas e **33 de 33** casos passando na aba Verificações.

**Sua revisão:** calcule à mão 18/12000×1000 = 1,5; (10+9)/(100+900) = 1,9%; (2×3+8×1)/4 = 3,5 h. Explique por que não usar média simples de percentuais. Verifique que `nivelRisco(0.6)` é `"alto"` e `nivelRisco(0.3)` é `"médio"`.

## Etapa 3 — Primeiro gráfico: barras de risco

```text
Etapa 3. Na aba Técnico, adicione barras horizontais dos 14 componentes
ordenadas por prob_defeito, eixo de 0 a 1 (formato percentual), uma cor por
nível de risco usando nivelRisco(), com legenda e tooltip mostrando componente,
módulo, probabilidade e cobertura. Preserve as abas e a aba Verificações.
Explique a diferença entre dado bruto e priorização visual e por que o eixo
precisa começar em zero.
```

**Resultado esperado:** barras interativas ordenadas, em três cores com legenda.

**Sua revisão:** PAY-091 em 75% e AUTH-002 em 65%, ambos "alto". Há 5 componentes alto, 5 médio e 4 baixo. As barras partem de zero e a ordem corresponde aos dados.

## Etapa 4 — Dispersão, heatmap, tabela e filtros

```text
Etapa 4. Na aba Técnico, adicione: (1) dispersão com prob_defeito no eixo x e
cobertura no eixo y, ambos de 0 a 1, no máximo três cores de risco, com o
quadrante prob >= 0,60 e cobertura < 0,60 destacado; (2) heatmap de defeitos
abertos por módulo e sprint; (3) tabela ordenável dos componentes; (4) filtros:
caixas de seleção de módulo (filtram barras, dispersão, tabela e heatmap) e
intervalo de sprints (filtra SOMENTE o heatmap), com texto na interface
explicando isso, botão para restaurar e mensagem quando nenhum módulo estiver
selecionado. Não some estoques entre sprints. Antes de entregar, descreva os
testes que você faria: todos os módulos, só Autenticação, nenhum módulo e
apenas a sprint 6.
```

**Resultado esperado:** painel técnico com três gráficos, tabela e filtros que reagem imediatamente.

**Sua revisão:** com só Autenticação e sprint 6, o heatmap mostra 14; o total global da sprint 6 é 31. AUTH-002 fica dentro do quadrante; PAY-091 está na fronteira de 60% de cobertura. Desmarque todos os módulos: deve aparecer a mensagem, sem erro no console.

## Etapa 5 — Aba Executivo: quatro KPIs

```text
Etapa 5. Na aba Executivo, construa uma decisão em destaque e quatro KPIs:
taxa de falha (meta <= 5%), MTTD (<= 4 h), MTTR (<= 12 h) e defeitos abertos
(<= 25), usando as funções de window.AtlasMetricas. Nos três primeiros compare
os últimos sete dias de execucoes_teste com os sete anteriores; no estoque,
compare sprint 6 e sprint 5. Mostre valor, unidade, meta, selo dentro/fora da
meta, diferença (em pontos percentuais para a taxa) e o período. Menor é melhor.
Agregue numeradores e denominadores; use médias ponderadas pelas falhas para os
tempos. Mostre cobertura (ponderada por LOC) e densidade como contexto estático,
sem tendência inventada. O Executivo é global: os filtros não o afetam.
```

**Resultado esperado:** indicadores com metas, tendências e recomendação baseada nos dados.

**Sua revisão:** o estoque total passa de 27 para 31 (+4), acima da meta 25. Confira manualmente ao menos um KPI somando as linhas dos sete dias (264 falhas em 3.992 execuções = 6,61%, +0,58 p.p.). "Dentro/fora da meta" e "melhor/pior que antes" são ideias diferentes: o MTTR melhorou, mas segue acima de 12 h.

## Etapa 6 — Histórico e previsão

```text
Etapa 6. No Executivo, adicione o gráfico de tendência: histórico dos períodos 1–5
(historico_defeitos) e previsão dos períodos 6–8 por regressão linear simples
calculada em JavaScript. Use cores diferentes, linha tracejada para o futuro e
janela futura sombreada. Não acrescente previsões aos dados observados.
Escreva uma nota dizendo que a sombra marca o futuro e não é intervalo de
confiança, e uma frase sobre a incerteza de ter só cinco observações.
```

**Resultado esperado:** gráfico de tendência com previsão claramente identificada.

**Sua revisão:** os valores devem ser aproximadamente 14,6; 13,0; 11,4 (inclinação −1,6 por período). São estimativas, não defeitos observados. Calcule a regressão à mão ou numa planilha para conferir.

## Etapa 7 — Kaplan-Meier

```text
Etapa 7. Na aba Técnico, implemente em JavaScript o estimador de Kaplan-Meier
para as duas versões de incidentes (semana = duração, falhou = evento), com
marcas de censura e intervalos de confiança de 95% (log-log, a variante usada
por lifelines). Mostre S(16) de cada versão e a diferença em pontos percentuais.
Explique a censura administrativa na semana 16 e que as curvas são globais por
versão e não respondem aos filtros, pois incidentes não tem módulo nem sprint.
Não alegue melhoria causal nem significância estatística pela aparência.
```

**Resultado esperado:** curvas integradas ao Técnico e interpretação correta da censura e da incerteza.

**Sua revisão:** atual 58,33%; anterior 52,78%; diferença de 5,56 p.p. Os intervalos de 95% se sobrepõem bastante (atual ≈ 40,7–72,4%; anterior ≈ 35,5–67,4%). Censura na semana 16 não é falha.

## Etapa 8 — Antipadrões e validação final

```text
Etapa 8. Na aba Antipadrões, crie um seletor com três cenários (eixo de barras
truncado, cores sem significado, volume sem denominador). Mostre lado a lado
uma versão rotulada ERRADO e outra CORRIGIDO e explique o efeito sobre a
decisão; use docs/antipadroes.md como base. Não substitua gráficos corretos do
painel pelas versões erradas. Depois faça uma revisão final: liste, em uma tabela,
cada requisito de docs/especificacao.md, se foi atendido e como você verificou.
Informe verificações que não conseguiu executar, como erros de console ou o
comportamento em tela estreita.
```

**Resultado esperado:** comparação errado/certo interativa e tabela de requisitos × evidência.

**Sua revisão:** não aceite "atendido" sem evidência. Você mesmo: abra o console (sem erros), percorra as quatro abas, teste os filtros, redimensione a janela e confirme **33 de 33** na aba Verificações. A justificativa dos antipadrões deve explicar a distorção.

## Etapa 9 — Explicar decisões e entregar

```text
Etapa 9. Leia meu registro em REGISTRO_IA.md e minha análise em RESPOSTA.md.
Faça uma revisão crítica: procure afirmações sem evidência, números sem fonte,
limitações omitidas e recomendações vagas. Sugira correções e faça perguntas
para que eu mesmo finalize a análise. Não invente testes executados nem decisões
que eu não registrei. Não escreva a recomendação por mim.
```

**Resultado esperado:** `RESPOSTA.md` escrito por você, `REGISTRO_IA.md` completo e `dashboard.html` reproduzível.

**Sua revisão:** responda com suas palavras: onde falta evidência, qual decisão recomenda e qual sugestão da IA você corrigiu ou confirmou com dados.

## Quando algo der errado

```text
Na etapa [número], fiz [ação] e vi [descrição ou mensagem de erro do console].
Eu esperava [critério da etapa]. Analise a causa usando o dashboard.html atual,
proponha a correção mínima, entregue o arquivo completo e diga como verificar.
Preserve os dados, os contratos e os casos de teste.
```

Se a prévia ficar em branco, abra o console (F12), copie a primeira mensagem de erro e envie. Causas comuns: biblioteca bloqueada por CDN, aspas em JSON embutido, e arquivo cortado por limite de tamanho da resposta (nesse caso peça o arquivo em partes ou sem comentários).

## Entrega

- `dashboard.html` final, abrindo no navegador sem servidor.
- Evidências: capturas das quatro abas, dos quatro KPIs e dos filtros; resultado "33 de 33" da aba Verificações.
- `REGISTRO_IA.md` com as nove etapas, incluindo uma sugestão da IA corrigida ou confirmada por você.
- `RESPOSTA.md` com recomendação autoral e evidências numéricas.
