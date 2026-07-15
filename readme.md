# Teste Técnico — Estágio - Ops Integradas | Méliuz
# Por Pablo Kauê Bastos

Solução para analisar testes A/B de cashback e decidir qual variante deve ser escalada para 100% do tráfego.

# Arquitetura

A solução é baseada em um único arquivo de system prompt (`prompt.md`), que funciona como o "cérebro" da análise. Não há um código específico responsável pela lógica de decisão: qualquer ferramenta de IA moderna (Claude, Claude Code, ChatGPT, Gemini ou Cursor), ao receber esse prompt juntamente com o dataset, executa o fluxo completo de análise.

A partir dessas instruções, a IA:

1. carrega e valida o CSV do teste;
2. calcula as métricas por variante (eficiência de cashback, margem, ticket médio e volume);
3. avalia a qualidade dos dados (amostra desbalanceada, outliers e inconsistências);
4. decide o grupo vencedor — ou explica por que ainda não é possível decidir;
5. gera um relatório executivo em Markdown;
6. registra o resultado em uma planilha de acompanhamento (CSV e, opcionalmente, Google Sheets).

Essa arquitetura foi escolhida porque atende ao requisito central do teste: processar qualquer dataset que siga o mesmo schema **sem alterar nenhum código**, apenas trocando o arquivo de entrada.

Além disso, concentrar toda a lógica de negócio em um único prompt facilita a reutilização, manutenção e evolução da solução, permitindo que alterações futuras nas regras de análise sejam feitas em um único ponto, independentemente da ferramenta de IA utilizada.

## Estrutura do repositório

```
.
├── prompt.md                     # instruções que a IA segue para analisar qualquer teste
├── datasets/                     # os 3 CSVs fornecidos no teste
├── relatorios/
│   ├── relatorio_teste_ab_parceiroA.md
│   ├── relatorio_teste_ab_parceiroB.md
│   ├── relatorio_teste_ab_parceiroC.md
│   └── registro_testes_ab.csv    # planilha de acompanhamento acumulativa
├── registrar_sheets.py           # sincroniza o CSV com o Google Sheets
└── readme.md
```

## Como rodar uma nova análise

### Utilizando Claude Code (fluxo recomendado)

1. Abra o projeto no Claude Code.
2. Certifique-se de que os arquivos `prompt.md` e o dataset desejado estejam disponíveis no projeto.
3. Solicite a análise em linguagem natural, por exemplo:

> Leia o `prompt.md` e analise "datasets/nome-do-dataset.csv" seguindo todas as instruções. Gere o relatório em Markdown e atualize `relatorios/registro_testes_ab.csv`.

O Claude Code utilizará o conteúdo do `prompt.md` como referência para executar toda a análise.

### Utilizando outros modelos (Claude.ai, ChatGPT, Gemini, Cursor...)

1. Abra o `prompt.md`.
2. Cole seu conteúdo nas instruções (System Prompt ou equivalente).
3. Envie o CSV que deseja analisar.
4. Solicite a análise em linguagem natural.

Exemplo:

> Analise "nome-do-dataset.csv" seguindo todas as instruções do prompt.

Ao final, a IA deverá gerar o relatório em Markdown e atualizar `registro_testes_ab.csv`, adicionando uma nova linha sem remover o histórico existente.

Nenhuma alteração no prompt ou na estrutura da solução é necessária para analisar novos experimentos.


## Critérios de decisão

A decisão é baseada principalmente na eficiência do cashback (comissão ÷ cashback), conforme definido no `prompt.md`.

Foi adotado um limiar operacional de **5%** para considerar uma diferença como relevante na ausência de testes estatísticos formais. Esse valor não pretende substituir métodos estatísticos, mas evitar recomendações baseadas em diferenças muito pequenas que possam representar apenas variações naturais dos dados.

Caso não exista evidência suficiente para recomendar uma variante com segurança, a solução retorna **"Sem decisão clara"**, justificando os motivos.

## Planilha de acompanhamento

Conforme solicitado no teste, todos os resultados gerados foram registrados em uma planilha pública.

Link:

https://docs.google.com/spreadsheets/d/1tuHcqpWGJHKou55jxUh3vYC4P49O5JgpQwvg8NN7pos/edit?gid=0#gid=0

## Integração com Google Sheets (diferencial)

Além da geração do CSV consolidado, desenvolvi o script `registrar_sheets.py`, responsável por sincronizar automaticamente o conteúdo de `relatorios/registro_testes_ab.csv` com uma planilha do Google Sheets utilizando a API oficial (`gspread`).

A integração foi utilizada durante o desenvolvimento para registrar automaticamente os resultados das análises.

Caso deseje reproduzir esse comportamento, basta configurar uma Service Account do Google Cloud, fornecer um arquivo `credentials.json` válido e informar o ID da planilha no script.

### Como funciona

O script:

- lê `relatorios/registro_testes_ab.csv`;
- autentica utilizando uma Service Account;
- sincroniza os registros com a planilha do Google Sheets.

### Sobre a credencial (`credentials.json`)

O arquivo de credenciais **não está incluído neste repositório** por questões de segurança.

Ele permanece listado no `.gitignore` e nunca foi versionado.

Ainda assim, o funcionamento da solução pode ser validado por meio da planilha pública disponibilizada acima ou utilizando credenciais próprias.

Na ausência dessa integração, a solução continua funcionando normalmente por meio do arquivo `registro_testes_ab.csv`, atendendo ao requisito mínimo do teste.

## Adendo: Parceiro C

Durante a análise do Parceiro C, foi identificado um comportamento incomum: o Grupo 2 apresentou comissão exatamente igual ao cashback em **100% das observações**, resultando em margem igual a zero e eficiência fixa de **1,0000** durante todo o período.

Esse padrão não é típico de dados transacionais reais e pode indicar um problema na origem dos dados (por exemplo, uma coluna duplicada ou erro no pipeline de processamento).

Por esse motivo, a solução optou por **não declarar um vencedor**, recomendando primeiro validar a integridade dos dados antes de qualquer decisão de escalonamento, mesmo com o Grupo 1 apresentando métricas aparentemente superiores.

Essa decisão segue o princípio definido no `prompt.md`: priorizar a confiabilidade da análise em vez de forçar uma recomendação quando existirem indícios de inconsistência nos dados.