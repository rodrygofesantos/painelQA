# Construindo dashboards com IA, passo a passo

**Disciplina: Engenharia de Software com IA**
Aula: Visualização Avançada de Dados de Qualidade
**Dados sintéticos para fins didáticos.**

Você será responsável por especificar, revisar, testar e explicar um software construído com assistência de IA. A IA ajuda a implementar; você verifica se o resultado atende aos requisitos. O produto é um dashboard Python/Streamlit com abas **Executivo** e **Técnico**.

## 1. Levar o projeto para a plataforma

Este roteiro é independente de fornecedor. Os recursos disponíveis dependem da plataforma, da conta e do ambiente utilizado.

- Se houver importação de repositório, use `https://github.com/rodrygofesantos/painelQA` em uma cópia de trabalho do aluno.
- Se houver anexos, baixe o ZIP em **Code → Download ZIP**, extraia e envie os arquivos da atividade. Para levar somente o material do aluno, execute `python scripts/empacotar_atividade.py` e envie `dist/painelqa-aluno.zip`.
- Se o ambiente não aceitar ZIP, envie `README.md`, este roteiro, os cinco CSVs de `data/`, `requirements.txt`, `src/painelqa/`, `tests/` e `app/dashboard.py`, preservando os caminhos ao salvar os arquivos gerados.

Para executar tudo dentro da plataforma, ela precisa oferecer **arquivos persistentes durante a atividade, Python 3.11+, instalação de dependências, terminal e prévia de aplicações Streamlit**. A etapa 1 verifica essas capacidades. Um chat que só gera texto pode ajudar na implementação, mas a execução deve ocorrer em outro ambiente Python com os comandos do README. Nesse caso, devolva à IA as mensagens de erro e os resultados reais. Se houver Python sem prévia web, valide cálculos e gráficos ali e execute o dashboard em um ambiente com prévia ou localmente.

Não é necessário publicar o dashboard na internet. A entrega pode usar uma prévia funcional ou execução local, acompanhada do código. Não use `solucao/` durante a atividade; ela fica disponível para a discussão posterior com o professor. Os CSVs já estão prontos: não é necessário regenerá-los para começar.

## 2. Prompt de contexto — cole uma vez

```text
Estou na disciplina Engenharia de Software com IA. Vou construir, em etapas,
um dashboard de qualidade do Projeto Atlas com Python e Streamlit.
Todos os dados são sintéticos para fins didáticos. Leia README.md e
os arquivos fornecidos antes de sugerir alterações. Não use solucao/.
Use os contratos de métricas e os CSVs originais; não invente dados nem
altere testes para fazer a implementação passar. Não treine um modelo de
risco: prob_defeito já é uma entrada sintética do cenário.
Todo texto, comentário e rótulo voltado ao aluno deve ser em português brasileiro.
Trabalhe somente na etapa que eu solicitar. Antes de implementar, explique
brevemente os arquivos que mudará e o resultado esperado. Depois, entregue
os arquivos, explique as escolhas e informe o que realmente executou.
Não declare que testes passaram ou que existe uma prévia sem verificar.
Ao terminar cada etapa, aguarde minha revisão antes de avançar.
```

## 3. Ciclo de trabalho em cada etapa

1. Cole o prompt da etapa, com os arquivos necessários disponíveis.
2. Execute ou abra o resultado. Confira os critérios de revisão abaixo.
3. Peça correções específicas quando encontrar diferenças; repita a verificação.
4. Registre em `REGISTRO_IA.md` o pedido, o resultado, a evidência e sua decisão.
5. Salve os arquivos antes de passar ao próximo prompt.

O registro deve distinguir **executado e aprovado**, **executado e falhou** e **não executado**. Uma imagem bonita ou a afirmação da IA não substitui verificação.

## Etapa 1 — Preparar o ambiente e entender os dados

```text
Inspecione o projeto recebido, sem usar solucao/. Confirme se este ambiente
permite ler arquivos, executar Python, instalar dependências e abrir uma prévia
Streamlit. Informe quais capacidades você realmente verificou. Se alguma faltar,
explique como continuar em um ambiente Python externo sem afirmar que executou.
Leia o README e os cinco CSVs com sep=";" e comment="#". Mostre nomes de colunas,
quantidades de linhas, unidades, valores ausentes e granularidade de cada arquivo.
Se houver terminal, instale requirements.txt e execute pytest -q: falhas por
NotImplementedError são esperadas nesta etapa. Não implemente as funções ainda.
```

**Resultado esperado:** Tabela dos cinco arquivos, diagnóstico do ambiente e saída real do teste inicial.

**Sua revisão:** São 14 componentes, 24 registros de sprint, 5 períodos, 72 observações de sobrevivência e 168 registros de execuções. Tempos vazios sem falhas não devem virar zero.

## Etapa 2 — Construir e verificar as métricas

```text
Implemente apenas src/painelqa/metricas.py conforme os contratos do README.
Explique densidade por KLOC, taxa agregada, média de tempos ponderada pelas falhas
e limites das três classes de risco. Preserve os testes existentes e os dados.
Execute pytest -q contra src, sem PAINELQA_SOLUCAO. Mostre a saída real e corrija
as falhas nesta implementação. Não prossiga para o dashboard nesta etapa.
```

**Resultado esperado:** Métricas implementadas, explicação das fórmulas e 26 testes passando no pacote do aluno.

**Sua revisão:** Calcule manualmente 18/12000*1000 = 1,5; (10+9)/(100+900) = 1,9%; (2*3+8*1)/4 = 3,5 h. Explique por que não usar média simples de percentuais.

## Etapa 3 — Criar o primeiro gráfico e a aba Técnico

```text
Implemente barras(dados) em src/painelqa/graficos.py: barras horizontais
ordenadas por prob_defeito, eixo de 0 a 1 e três cores com legenda de risco.
Em app/dashboard.py, mantenha as abas Executivo e Técnico e adicione as barras
na aba Técnico. Preserve o heatmap já pronto. Mostre os componentes associados
aos quatro módulos e explique a diferença entre dado bruto e priorização visual.
Execute o aplicativo, se o ambiente permitir, e informe como abrir a prévia.
```

**Resultado esperado:** Primeira versão executável do dashboard com barras e heatmap.

**Sua revisão:** Confira PAY-091 em 75% e AUTH-002 em 65%; as barras partem de zero e a ordem corresponde aos dados.

## Etapa 4 — Adicionar dispersão, heatmap e filtros

```text
Implemente dispersao(dados): prob_defeito no eixo x, cobertura no eixo y,
ambos entre 0 e 1; no máximo três cores de risco. Destaque p >= 0,60 e cobertura
< 0,60. Adicione à aba Técnico filtros de módulo e intervalo de sprints.
O módulo filtra barras, dispersão, tabela e heatmap; sprint filtra só o heatmap.
Explique isso na interface, pois componentes não têm histórico por sprint.
Trate seleção vazia com mensagem. Teste todos os módulos, só Autenticação,
nenhum módulo e apenas a sprint 6. Não some estoques entre sprints.
```

**Resultado esperado:** Dashboard técnico com três gráficos, tabela e filtros funcionando.

**Sua revisão:** Autenticação deve mostrar 14 na sprint 6; o total global é 31. AUTH-002 fica no quadrante; PAY-091 está na fronteira de cobertura de 60%.

## Etapa 5 — Construir a aba Executivo

```text
Complete a aba Executivo com quatro KPIs: taxa de falha (meta <= 5%),
MTTD (<= 4 h), MTTR (<= 12 h) e defeitos abertos (<= 25). Use as funções de
metricas.py. Nos três primeiros, compare os últimos sete dias disponíveis
com os sete anteriores; no estoque, compare sprint 6 e sprint 5.
Mostre valor, meta, diferença, unidade e período de comparação. Menor é melhor.
A diferença de taxas deve ser em pontos percentuais. Não invente histórico
para cobertura ou densidade. Apresente esses dois como contexto estático,
ponderando cobertura por LOC. Adicione uma recomendação baseada nos dados.
Mantenha o Executivo global; os filtros ficam restritos ao Técnico.
```

**Resultado esperado:** Dashboard executivo com quatro indicadores, metas, tendências e recomendação.

**Sua revisão:** O estoque total passa de 27 para 31: +4, acima da meta 25. Confira manualmente ao menos um KPI usando as linhas do período informado.

## Etapa 6 — Separar histórico e previsão

```text
Implemente tendencia(dados) usando regressão linear sobre os períodos 1–5
de historico_defeitos.csv e preveja 6–8. Exiba no Executivo o histórico e a
previsão em cores diferentes, linha futura tracejada e janela futura sombreada.
Não acrescente previsões ao CSV de observações. Explique que a sombra marca
o futuro e não um intervalo de confiança. Escreva uma frase de incerteza,
considerando que só existem cinco observações.
```

**Resultado esperado:** Gráfico de tendência integrado ao Executivo com previsão identificada.

**Sua revisão:** A regressão linear simples deve produzir aproximadamente 14,6; 13,0; 11,4. Esses números são estimativas, não defeitos já observados.

## Etapa 7 — Comparar versões com Kaplan-Meier

```text
Implemente sobrevivencia(dados) com lifelines.KaplanMeierFitter. Use semana
como duração e falhou como indicador de evento. Inclua no Técnico curvas das
duas versões, marcas de censura e intervalos de confiança de 95%.
Explique que as curvas são globais por versão e não respondem aos filtros
de módulo/sprint porque esses campos não existem em incidentes.csv.
Calcule S(16) e a diferença em pontos percentuais, sem alegar melhoria causal
ou significância estatística apenas pela aparência das curvas.
```

**Resultado esperado:** Curvas integradas ao Técnico e interpretação da censura e da incerteza.

**Sua revisão:** Atual: 58,33%; anterior: 52,78%; diferença: 5,56 pontos percentuais. Censura na semana 16 não significa falha.

## Etapa 8 — Revisar um antipadrão e validar o produto

```text
Escolha um gráfico do painel e produza, em seção didática separada,
uma versão explicitamente rotulada ERRADA e outra CORRIGIDA. Use eixo de barras
truncado, cores sem significado ou volume sem denominador. Explique o efeito
sobre a decisão. Não substitua o gráfico correto do painel pela versão errada.
Execute pytest -q no pacote do aluno e teste a aplicação com seleção vazia,
um módulo, uma sprint e todos os módulos. Confira os números com os CSVs.
Liste os testes realmente executados e qualquer verificação ainda pendente.
Entregue os arquivos atualizados e o comando de execução, não apenas imagens.
```

**Resultado esperado:** Comparação errado/certo, código final e registro dos testes realizados.

**Sua revisão:** A justificativa precisa explicar a distorção. Revise legendas, unidades, metas, janelas de previsão e o comportamento dos filtros.

## Etapa 9 — Explicar decisões e entregar

```text
Leia meu registro em REGISTRO_IA.md e minha análise em RESPOSTA.md.
Faça uma revisão crítica: procure afirmações sem evidência, números sem fonte,
limitações omitidas e recomendações vagas. Sugira correções e perguntas para
que eu mesmo finalize a análise. Não invente testes executados nem decisões
que eu não registrei. Resuma como executar o dashboard e quais arquivos entregar.
```

**Resultado esperado:** RESPOSTA.md escrito pelo aluno, REGISTRO_IA.md e dashboard reproduzível.

**Sua revisão:** Responda com suas palavras: onde falta evidência, qual decisão recomenda e qual sugestão da IA você corrigiu ou confirmou com dados.

## Quando algo der errado

```text
Na etapa [número], executei [comando ou ação] e obtive [saída real].
Eu esperava [critério do roteiro]. Analise a causa usando os arquivos atuais,
proponha uma correção mínima e explique como verificá-la. Preserve os CSVs,
os contratos e os testes existentes. Informe se precisar de algum arquivo.
```

## Entrega

- Código das métricas, gráficos e dashboard, com instruções para reproduzir.
- Evidências dos quatro KPIs e dos gráficos, comparação errado/certo e funcionamento dos filtros.
- Saída real dos testes do aluno e limitações do ambiente que impediram alguma verificação.
- `REGISTRO_IA.md` com as nove etapas, incluindo uma sugestão da IA corrigida ou validada por você.
- `RESPOSTA.md` com recomendação autoral e evidências numéricas.

O notebook `01_atividade.ipynb` acompanha os mesmos prompts e oferece espaço para executar código e registrar interpretações. Ele é opcional quando a plataforma trabalha diretamente com os arquivos Python; não é preciso executar a mesma atividade duas vezes.
