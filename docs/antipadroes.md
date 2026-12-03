# Antipadrões de visualização

Dados sintéticos para fins didáticos.

Estas comparações também existem de forma interativa na aba Antipadrões do dashboard (etapa 8). Professor: recrie as imagens com `python docs/gerar_antipadroes.py`.

## Eixo truncado

![Comparação de eixo truncado e eixo começando em zero](imagens/eixo.png)

O salto de 12 para 14 defeitos parece desproporcional quando a barra começa em 11. Barras codificam magnitude pelo comprimento: começar em zero preserva a comparação (+2, ou 16,7%).

## Excesso de cores

![Comparação de arco-íris e cor consistente](imagens/cores.png)

As seis cores sugerem categorias que não existem. Uma cor mantém a atenção na evolução do mesmo módulo. No gráfico de risco, três cores são úteis porque representam categorias definidas.

## Métrica de vaidade

![Volume de testes versus taxa de falha](imagens/vaidade.png)

Neste exemplo adicional, o volume sobe de 100 para 200 testes, mas as falhas sobem de 10 para 30. A taxa piora de 10% para 15%. Exibir o denominador e a meta de 5% permite avaliar o resultado. Volume pode ajudar a planejar capacidade, mas sozinho não demonstra qualidade.
