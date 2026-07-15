# Relatório Executivo — Teste A/B de Cashback

## Resumo Executivo

- **Grupo vencedor:** Grupo 1
- **Decisão confiável:** Sim
- **Recomendação:** Escalar Grupo 1 para 100% do tráfego

O **Grupo 1** venceu o experimento de forma inequívoca: apresentou a maior eficiência de cashback (Comissão/Cashback) — **2.7500** — uma vantagem de **50.00%** sobre o segundo colocado (Grupo 2, 1.8334), muito acima do limite mínimo de 5% definido nas regras de decisão. Diferentemente de um cenário de trade-off, o Grupo 1 também liderou nas métricas complementares — maior GMV, maior margem absoluta e maior número de compradores entre as três variantes — configurando superioridade consistente nas principais métricas do experimento. Os três grupos possuem exatamente o mesmo número de dias observados (61 dias cada) e nenhuma linha foi descartada por inconsistência, o que reforça a confiabilidade da decisão.

## Visão Geral do Experimento

| Item | Valor |
|---|---|
| Parceiro | Parceiro B |
| Período do experimento | 2011-05-01 a 2011-06-30 |
| Quantidade de variantes | 3 (Grupo 1, Grupo 2, Grupo 3) |
| Número total de registros (raw) | 183 |
| Número de linhas válidas | 183 |
| Número de linhas descartadas | 0 |
| Compradores totais | 18.471 |
| GMV total | R$ 9.586.800,00 |
| Cashback total | R$ 572.226,00 |
| Comissão total | R$ 1.054.546,00 |

## Qualidade dos Dados

- **Linhas descartadas:** 0 (nenhuma linha apresentou data inválida, valor monetário corrompido, campo de grupo vazio ou número negativo).
- **Dias observados por grupo:** todos os grupos possuem 61 dias observados, sem duplicidade de datas dentro de cada grupo — grupos perfeitamente balanceados em termos temporais.
- **Outliers (regra IQR sobre "vendas totais" por grupo):** 61 observações por grupo; foram identificados 2 outliers em cada um dos três grupos — distribuição simétrica entre variantes, sem viés aparente de um grupo específico.
- **Margem negativa:** não identificada em nenhum grupo.
- **Cashback desproporcional (cashback como % do GMV):**
  - Grupo 1: 4.00% do GMV
  - Grupo 2: 6.00% do GMV
  - Grupo 3: 9.00% do GMV

- **Observação:** a comissão como percentual do GMV é praticamente idêntica entre os três grupos (~11,0%), o que confirma que a diferença de eficiência é explicada quase exclusivamente pela variação no percentual de cashback distribuído (4,00% no Grupo 1 vs. 9,00% no Grupo 3).

## Métricas Consolidadas

| Grupo | Compradores | GMV | Cashback | Comissão | Margem | Eficiência | Ticket Médio | Dias Observados |
|---|---|---|---|---|---|---|---|---|
| Grupo 1 | 7.990 | R$ 4.093.818,00 | R$ 163.751,00 | R$ 450.321,00 | R$ 286.570,00 | 2.7500 | R$ 512,37 | 61 |
| Grupo 2 | 5.452 | R$ 2.863.019,00 | R$ 171.778,00 | R$ 314.935,00 | R$ 143.157,00 | 1.8334 | R$ 525,13 | 61 |
| Grupo 3 | 5.029 | R$ 2.629.963,00 | R$ 236.697,00 | R$ 289.290,00 | R$ 52.593,00 | 1.2222 | R$ 522,96 | 61 |

## Comparação das Variantes

**Grupo 1 (1º lugar — vencedor):**
- Ponto forte: maior eficiência de cashback (2.7500), maior GMV (R$ 4.093.818,00), maior margem absoluta (R$ 286.570,00) e maior número de compradores (7.990) — lidera em todas as métricas principais do experimento.
- Ponto forte: menor proporção de cashback sobre GMV (4.00%), indicando que o menor incentivo distribuído não prejudicou a conversão — pelo contrário, esteve associado ao maior volume de compradores.
- Ponto fraco: nenhum ponto fraco relevante identificado nos dados; é a variante dominante no experimento.

**Grupo 2 (2º lugar):**
- Ponto forte: posição intermediária em todas as métricas.
- Ponto fraco: eficiência 50.00% inferior ao Grupo 1, cashback proporcional mais alto (6.00% do GMV) e menor margem absoluta.

**Grupo 3 (3º lugar):**
- Ponto forte: nenhuma métrica em que lidere.
- Ponto fraco: menor eficiência (1.2222), menor margem absoluta (R$ 52.593,00), menor GMV e menor número de compradores, associado ao maior percentual de cashback sobre GMV (9.00%) — o incentivo mais alto não converteu em melhor desempenho, sugerindo ineficiência na alocação do cashback.

Diferentemente de outros testes onde pode haver trade-off entre volume e eficiência, neste experimento o Grupo 1 apresenta **superioridade consistente** em todas as métricas relevantes (eficiência, GMV, margem e compradores), o que fortalece a confiabilidade da decisão.

## Pontos Positivos

- Todos os grupos possuem exatamente 61 dias observados, sem lacunas ou duplicidade de datas.
- Nenhuma linha foi descartada por inconsistência (100% dos registros aproveitados).
- Nenhum grupo apresentou margem negativa.
- A comissão percentual sobre o GMV é praticamente idêntica entre os grupos (~11,0%), isolando o cashback como principal variável de diferenciação.
- O Grupo 1 lidera simultaneamente em eficiência, GMV, margem e compradores — cenário raro de superioridade consistente que reduz a ambiguidade da decisão.
- A vantagem de eficiência do Grupo 1 (50.00%) está muito acima do limite mínimo de 5% exigido.

## Pontos de Atenção

- O período do experimento (61 dias, maio-junho de 2011) é relativamente curto; recomenda-se observar se o padrão se mantém em janelas mais longas antes de decisões de investimento de longo prazo.
- Foram identificados outliers pontuais (2 por grupo) em "vendas totais"; não foram descartados pois não configuram erro de dado, mas merecem revisão qualitativa (ex.: campanhas específicas ou sazonalidade de datas comemorativas no período).

## Riscos

- **Sazonalidade:** o período cobre apenas maio e junho; picos identificados via IQR podem estar associados a eventos pontuais que não se repetem em outras janelas do ano.
- **Ausência de teste estatístico de significância:** a decisão segue estritamente a metodologia definida (eficiência + vantagem relevante + consistência), mas não foi aplicado um teste de hipótese formal para quantificar a significância estatística da diferença observada.
- **Volume amostral:** compradores totais do experimento (18.471) são adequados, mas a robustez da decisão pode ser reforçada com mais ciclos de coleta antes da escalada definitiva para 100% do tráfego.

## Conclusão

O **Grupo 1** é a variante vencedora do experimento, com eficiência de cashback de 2.7500 — 50.00% superior ao segundo colocado — e liderança simultânea em GMV, margem absoluta e número de compradores. Os dados são consistentes (sem margem negativa, sem linhas descartadas, dias observados idênticos entre grupos), o que confere alta confiabilidade à decisão segundo os critérios estabelecidos na metodologia.

## Recomendação Final

**Variante recomendada para escalar a 100% do tráfego: Grupo 1.**

Motivo: o Grupo 1 atende integralmente aos critérios de decisão — maior eficiência de cashback, vantagem de 50.00% sobre o segundo colocado (acima do mínimo de 5%), quantidade de dias idêntica entre grupos, dados consistentes e, adicionalmente, superioridade nas métricas complementares (GMV, margem e compradores). Não há trade-offs relevantes que exijam ponderação adicional antes da escalada.

---
*Relatório gerado em 2026-07-15 com base no arquivo `dataset_02_parceiroB.csv` (dados brutos preservados sem alteração; todas as transformações foram realizadas em memória).*
