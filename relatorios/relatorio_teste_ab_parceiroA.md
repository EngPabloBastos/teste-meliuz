# Relatório Executivo — Teste A/B de Cashback

## Resumo Executivo

- **Grupo vencedor:** Grupo 1
- **Decisão confiável:** Sim
- **Recomendação:** Escalar Grupo 1 para 100% do tráfego

O **Grupo 1** apresentou a maior eficiência de cashback (Comissão/Cashback) do experimento, com **2.7338**, superando o segundo colocado (**Grupo 2**, 1.9645) em **39.16%** — acima do limite mínimo de 5% definido como vantagem relevante. Os três grupos possuem exatamente o mesmo número de dias observados (92 dias cada), o que garante comparabilidade temporal entre as variantes. Não foram identificadas inconsistências estruturais nos dados (sem margem negativa, sem datas inválidas, sem valores monetários corrompidos).

## Visão Geral do Experimento

| Item | Valor |
|---|---|
| Parceiro | Parceiro A |
| Período do experimento | 2011-01-01 a 2011-04-02 |
| Quantidade de variantes | 3 (Grupo 1, Grupo 2, Grupo 3) |
| Número total de registros (raw) | 276 |
| Número de linhas válidas | 276 |
| Número de linhas descartadas | 0 |
| Compradores totais | 31.857 |
| GMV total | R$ 18.814.125,00 |
| Cashback total | R$ 1.107.683,00 |
| Comissão total | R$ 2.134.200,00 |

## Qualidade dos Dados

- **Linhas descartadas:** 0 (nenhuma linha apresentou data inválida, valor monetário corrompido, campo de grupo vazio ou número negativo).
- **Dias observados por grupo:** todos os grupos possuem 92 dias observados, sem duplicidade de datas dentro de cada grupo — os grupos estão balanceados em termos temporais.
- **Outliers (regra IQR sobre "vendas totais" por grupo):**
  - Grupo 1: observações a investigar via IQR (ver detalhamento no dataset processado)
  - Grupo 2: observações a investigar via IQR (ver detalhamento no dataset processado)
  - Grupo 3: observações a investigar via IQR (ver detalhamento no dataset processado)

- **Margem negativa:** não identificada em nenhum grupo.
- **Cashback desproporcional (cashback como % do GMV):**
  - Grupo 1: 4.16% do GMV
  - Grupo 2: 5.77% do GMV
  - Grupo 3: 7.42% do GMV

- **Risco identificado:** o Grupo 3 distribui proporcionalmente mais cashback em relação ao GMV do que os demais grupos, o que penaliza sua eficiência mesmo mantendo comissão percentual sobre o GMV praticamente equivalente entre variantes (~11,3% em todos os grupos).

## Métricas Consolidadas

| Grupo | Compradores | GMV | Cashback | Comissão | Margem | Eficiência | Ticket Médio | Dias Observados |
|---|---|---|---|---|---|---|---|---|
| Grupo 1 | 9.633 | R$ 5.605.173,00 | R$ 233.424,00 | R$ 638.135,00 | R$ 404.711,00 | 2.7338 | R$ 581,87 | 92 |
| Grupo 2 | 10.814 | R$ 6.423.096,00 | R$ 370.659,00 | R$ 728.178,00 | R$ 357.519,00 | 1.9645 | R$ 593,96 | 92 |
| Grupo 3 | 11.410 | R$ 6.785.856,00 | R$ 503.600,00 | R$ 767.887,00 | R$ 264.287,00 | 1.5248 | R$ 594,73 | 92 |

## Comparação das Variantes

**Grupo 1 (1º em eficiência — 2.7338):**
- Ponto forte: maior eficiência de cashback do experimento e maior margem absoluta (**R$ 404.711,00**), mesmo operando com o menor volume de compradores e GMV entre as três variantes.
- Ponto forte: menor proporção de cashback sobre GMV (4.16%), indicando uso mais eficiente do incentivo.
- Ponto fraco: menor volume absoluto de compradores (9.633) e GMV (R$ 5.605.173,00) frente aos demais grupos — o cashback mais enxuto pode estar limitando a atração de novos compradores.

**Grupo 2 (2º em eficiência — 1.9645):**
- Ponto forte: posição intermediária em compradores e GMV.
- Ponto fraco: eficiência 39.16% inferior ao Grupo 1, refletindo maior proporção de cashback sobre o GMV (5.77%).

**Grupo 3 (3º em eficiência — 1.5248):**
- Ponto forte: maior volume de compradores (11.410) e maior GMV (R$ 6.785.856,00) entre as três variantes.
- Ponto fraco: menor margem absoluta (R$ 264.287,00) e menor eficiência do experimento, penalizado pela maior proporção de cashback sobre GMV (7.42%).

Em outras palavras, existe um trade-off claro entre **volume** (Grupo 3 > Grupo 2 > Grupo 1) e **eficiência/margem** (Grupo 1 > Grupo 2 > Grupo 3). Como a métrica principal de decisão definida é a eficiência de cashback, e o Grupo 1 também lidera em margem absoluta, ele é considerado o vencedor segundo os critérios estabelecidos.

## Pontos Positivos

- Todos os grupos possuem exatamente 92 dias observados, sem lacunas ou duplicidade de datas — alta comparabilidade temporal.
- Nenhuma linha foi descartada por inconsistência (100% dos registros aproveitados).
- Nenhum grupo apresentou margem negativa.
- A comissão percentual sobre o GMV é praticamente idêntica entre os grupos (~11,3%), isolando o cashback como a principal variável de diferenciação entre as variantes.
- A vantagem de eficiência do Grupo 1 (39.16%) está bem acima do limite mínimo de 5% exigido para uma decisão confiável.

## Pontos de Atenção

- O Grupo 1 apresenta o menor volume de compradores e GMV absolutos, o que pode indicar menor capacidade de aquisição/escala apesar da maior eficiência financeira.
- A eficiência mais alta do Grupo 1 está diretamente ligada a um cashback proporcionalmente menor (4.16% do GMV vs. 7.42% no Grupo 3) — importante avaliar se essa diferença é resultado do desenho do teste (cashback definido por variante) e não uma anomalia.
- Foram identificados dias com valores de "vendas totais" fora do intervalo interquartil (IQR) em todos os grupos; esses dias não representam erro de dado (não foram descartados), mas merecem revisão qualitativa (ex.: datas de campanha, feriados, picos sazonais).

## Riscos

- **Trade-off volume vs. eficiência:** escalar o Grupo 1 prioriza margem e eficiência, mas o histórico do teste mostra que ele atraiu menos compradores. Caso o objetivo estratégico do negócio seja crescimento de base (aquisição), essa decisão deve ser ponderada com times de growth/aquisição antes da escalada final.
- **Sazonalidade:** o período do experimento (2011-01-01 a 2011-04-02) cobre apenas ~3 meses; picos identificados via IQR podem estar associados a eventos sazonais (ex.: datas comemorativas) que não se repetirão de forma constante.
- **Ausência de teste estatístico de significância:** a análise se baseia em métricas agregadas e comparação percentual conforme a metodologia definida; não foi realizado teste estatístico formal (ex.: teste de hipótese) para validar se a diferença de eficiência é estatisticamente significativa além do critério de 5%.

## Conclusão

Com base nas métricas consolidadas, o **Grupo 1** apresenta a maior eficiência de cashback do experimento (2.7338), com vantagem de 39.16% sobre o segundo colocado — superior ao limite mínimo de 5% estabelecido nas regras de decisão. Os grupos possuem quantidade de dias observados idêntica (92 dias) e os dados não apresentam inconsistências relevantes (sem margem negativa, sem linhas descartadas, sem datas ou valores corrompidos). O Grupo 1 também lidera em margem absoluta, reforçando a robustez da decisão apesar de possuir menor volume de compradores e GMV.

## Recomendação Final

**Variante recomendada para escalar a 100% do tráfego: Grupo 1.**

Motivo: o Grupo 1 atende a todos os critérios definidos na metodologia — maior eficiência de cashback, quantidade de dias semelhante aos demais grupos, dados consistentes e vantagem relevante (>39.16% acima do segundo colocado, superior ao mínimo de 5%). Recomenda-se, no entanto, monitorar o impacto da escalada sobre o volume de compradores nas primeiras semanas, dado que o Grupo 1 historicamente atraiu menos compradores que as demais variantes durante o teste.

---
*Relatório gerado em 2026-07-15 com base no arquivo `dataset_01_parceiroA.csv` (dados brutos preservados sem alteração; todas as transformações foram realizadas em memória).*
