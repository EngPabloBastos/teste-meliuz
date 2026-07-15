# Relatório Executivo — Teste A/B de Cashback

## Resumo Executivo

- **Grupo com melhor desempenho nas métricas:** Grupo 1
- **Decisão confiável:** Não — decisão **condicional**, sujeita a uma inconsistência crítica identificada nos dados
- **Recomendação:** **Não escalar imediatamente.** Validar a integridade dos dados de comissão/cashback do Grupo 2 junto à engenharia/BI antes de qualquer decisão de escalada. Após validação, se os números se confirmarem, o Grupo 1 é o candidato natural à escalada.

O **Grupo 1** apresentou a maior eficiência de cashback (Comissão/Cashback) do experimento — **1.4000** — contra **1.0000** do Grupo 2, uma vantagem de **40.00%**, acima do limite mínimo de 5%. O Grupo 1 também lidera em GMV, margem absoluta e compradores. **Entretanto**, foi identificada uma inconsistência grave nos dados do **Grupo 2**: em **100% dos 45 registros**, o valor de comissão é exatamente igual ao valor de cashback, resultando em margem igual a zero e eficiência igual a 1,0000 todos os dias, sem nenhuma variação. Essa uniformidade perfeita não é compatível com o comportamento esperado de dados transacionais reais e sugere um problema no pipeline de dados (ex.: coluna de cashback duplicada a partir da coluna de comissão) — e não necessariamente uma característica real do grupo. Por esse motivo, embora as métricas favoreçam numericamente o Grupo 1, a comparação entre os grupos não deve ser considerada totalmente confiável até que essa anomalia seja validada.

## Visão Geral do Experimento

| Item | Valor |
|---|---|
| Parceiro | Parceiro C |
| Período do experimento | 2011-07-01 a 2011-08-14 |
| Quantidade de variantes | 2 (Grupo 1, Grupo 2) |
| Número total de registros (raw) | 90 |
| Número de linhas válidas | 90 |
| Número de linhas descartadas | 0 |
| Compradores totais | 9.071 |
| GMV total | R$ 3.423.695,00 |
| Cashback total | R$ 204.891,00 |
| Comissão total | R$ 239.660,00 |

**Observação:** este experimento possui apenas **2 variantes** (Grupo 1 e Grupo 2), diferentemente dos testes anteriores da série (3 variantes).

## Qualidade dos Dados

- **Linhas descartadas:** 0 (nenhuma linha apresentou data inválida, valor monetário corrompido, campo de grupo vazio ou número negativo — todas as 90 linhas passaram na validação estrutural).
- **Dias observados por grupo:** ambos os grupos possuem 45 dias observados, sem duplicidade de datas — balanceamento temporal adequado.
- **Outliers (regra IQR sobre "vendas totais"):** nenhum outlier identificado em nenhum dos dois grupos.
- **⚠️ Inconsistência crítica identificada:** no **Grupo 2**, comissão e cashback são **exatamente iguais em 100% das 45 linhas** (45 de 45), resultando em margem = R$ 0,00 em todos os dias e eficiência = 1,0000 sem qualquer variação ao longo de 45 dias consecutivos. No Grupo 1, por contraste, nenhuma linha apresenta essa igualdade (0 de 45). Esse padrão perfeito e sem ruído é estatisticamente improvável em dados reais de comissão/cashback e deve ser tratado como **risco de qualidade de dados**, não como um resultado de negócio genuíno.
- **Margem zero:** o Grupo 2 apresenta margem exatamente igual a zero em todos os dias — tecnicamente não é uma margem negativa, mas configura uma situação limite (comissão recebida integralmente repassada como cashback, sem lucro), o que também é atípico.

## Métricas Consolidadas

| Grupo | Compradores | GMV | Cashback | Comissão | Margem | Eficiência | Ticket Médio | Dias Observados |
|---|---|---|---|---|---|---|---|---|
| Grupo 1 | 4.549 | R$ 1.738.460,00 | R$ 86.924,00 | R$ 121.693,00 | R$ 34.769,00 | 1.4000 | R$ 382,16 | 45 |
| Grupo 2 | 4.522 | R$ 1.685.235,00 | R$ 117.967,00 | R$ 117.967,00 | R$ 0,00 | 1.0000 | R$ 372,67 | 45 |

## Comparação das Variantes

**Grupo 1:**
- Ponto forte: maior eficiência (1.4000), maior margem absoluta (R$ 34.769,00), maior GMV e maior número de compradores.
- Ponto forte: dados de comissão e cashback variam dia a dia de forma independente, como esperado em um cenário transacional real — nenhum indício de anomalia estrutural.
- Ponto de atenção: nenhum problema de qualidade de dado identificado nesta variante.

**Grupo 2:**
- Ponto fraco (métrica): menor eficiência (1.0000), margem zerada, menor GMV e menor número de compradores.
- **Ponto crítico (qualidade de dado):** comissão e cashback idênticos em 100% dos registros — padrão que não deve ocorrer naturalmente e compromete a confiabilidade de qualquer comparação direta com o Grupo 1. Não é possível afirmar, com os dados disponíveis, se este é o comportamento real do grupo ou um erro de captura/pipeline.

A comparação de eficiência entre os grupos é matematicamente válida com os dados fornecidos, mas a **origem da diferença** não pode ser atribuída com segurança a uma característica real do Grupo 2 devido à anomalia identificada. Isso reduz a confiabilidade da decisão, mesmo com uma vantagem percentual (39,99%) muito acima do mínimo de 5%.

## Pontos Positivos

- Nenhuma linha foi descartada por inconsistência estrutural (100% dos registros aproveitados na validação inicial).
- Ambos os grupos possuem exatamente 45 dias observados, sem lacunas ou duplicidade de datas.
- Nenhum outlier relevante identificado em "vendas totais" em nenhum dos grupos.
- O Grupo 1 apresenta dados consistentes e variáveis dia a dia, sem sinais de anomalia.

## Pontos de Atenção

- O Grupo 2 apresenta comissão idêntica ao cashback em 100% dos dias — padrão que exige validação técnica antes de qualquer uso desses dados para decisão de negócio.
- O experimento possui apenas 2 variantes, diferentemente da estrutura de 3 grupos observada em testes anteriores da série — não é um problema em si, mas deve ser confirmado que o desenho do teste realmente previa apenas 2 grupos para este parceiro.
- O período de 45 dias por grupo é relativamente curto; mesmo após validação da anomalia, recomenda-se um horizonte mais longo antes da escalada definitiva.

## Riscos

- **Risco de qualidade de dado (crítico):** a igualdade perfeita entre comissão e cashback no Grupo 2 pode indicar erro de pipeline (ex.: coluna de cashback populada incorretamente a partir da coluna de comissão), o que invalidaria a comparação de eficiência entre os grupos até correção.
- **Risco de decisão precipitada:** caso a anomalia seja, de fato, um erro de dado, o valor real de cashback do Grupo 2 pode ser diferente do reportado — o que poderia alterar significativamente (para mais ou para menos) a eficiência real dessa variante e, consequentemente, o resultado da comparação.
- **Amostra e sazonalidade:** 45 dias por grupo é um período moderado; picos sazonais de julho/agosto não foram observados como outliers, mas o horizonte ainda é limitado para conclusões de longo prazo.

## Conclusão

Com base estritamente nas métricas calculadas, o **Grupo 1** apresenta desempenho superior ao Grupo 2 em todas as dimensões avaliadas (eficiência, margem, GMV e compradores), com vantagem de eficiência de 40.00%, acima do critério mínimo de 5%. Entretanto, a presença de uma inconsistência estrutural grave nos dados do Grupo 2 — comissão idêntica ao cashback em 100% das observações — compromete a confiabilidade plena da comparação. Por prudência e em linha com o princípio de nunca forçar uma decisão sobre dados inconsistentes, a decisão é classificada como **condicional**.

## Recomendação Final

**Não existem evidências suficientes para recomendar a escalada definitiva de uma variante neste momento, devido a uma inconsistência crítica nos dados do Grupo 2.**

Motivo: embora o Grupo 1 lidere em todas as métricas de negócio (eficiência 40.00% superior, maior margem, GMV e compradores) e os dois grupos tenham quantidade de dias idêntica, os dados do Grupo 2 apresentam um padrão de igualdade perfeita entre comissão e cashback em 100% dos registros — um sinal característico de erro de captura/pipeline, e não necessariamente um comportamento real do grupo. Antes de escalar, recomenda-se:

1. Validar com a equipe de dados/engenharia a origem dos valores de comissão e cashback do Grupo 2.
2. Reprocessar o teste com os dados corrigidos, caso a anomalia seja confirmada como erro.
3. Caso os valores sejam confirmados como corretos (ex.: regra de negócio específica em que 100% da comissão é repassada como cashback para o Grupo 2), reavaliar a comparação — o Grupo 1 seguiria como a variante recomendada, dado que lidera com folga em todas as métricas de negócio mesmo nesse cenário.

---
*Relatório gerado em 2026-07-15 com base no arquivo `dataset_03_parceiroC.csv` (dados brutos preservados sem alteração; todas as transformações foram realizadas em memória).*
