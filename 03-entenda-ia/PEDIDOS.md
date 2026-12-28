# Os pedidos da aula Entenda a IA

Copie um pedido por vez, cole no Claude e confira o resultado antes de passar para o próximo. No GitHub, cada quadro tem um botão de copiar no canto.

Funcionam na pasta `comecar`. No seu trabalho, troque o nome da pasta e dos arquivos pelos seus.

# Parte 1: um pedido por profissão

## RH: da anotação solta à vaga pronta

```text
Leia as anotações da vaga na pasta rh.
Escreva três coisas em um arquivo só, vaga.md:
1. O anúncio da vaga, com até 150 palavras.
2. Seis perguntas de entrevista, cada uma com o que uma boa resposta mostra.
3. O plano da primeira semana, dia por dia.
Se alguma exigência não puder entrar no anúncio, deixe de fora e me explique por quê.
Se faltar alguma informação, escreva “a confirmar”. Não invente.
```

**Cuidado:** A IA não escolhe candidato. Currículo tem dado pessoal: só use com autorização.

## Financeiro: o dinheiro que saiu duas vezes

```text
Compare o extrato de novembro com a planilha de contas, na pasta financeiro.
Quero três listas: cobrança repetida, saída que não está na planilha e conta marcada como paga que não saiu do banco.
Depois, o total que entrou, o total que saiu e a diferença.
Faça as somas com um cálculo de verdade, não de cabeça.
Grave em conferencia.md, em uma página.
Se faltar alguma informação, escreva “a confirmar”. Não invente.
```

**Cuidado:** Confira no banco antes de pagar ou pedir estorno.

## Vendas: da reunião à proposta no mesmo dia

```text
Leia as anotações da reunião e a tabela de preços, na pasta vendas.
Escreva em proposta.md:
1. A proposta para a cliente, com a conta aberta item por item.
2. A mensagem curta para enviar junto, no WhatsApp.
3. A lista do que eu preciso resolver antes de enviar.
Não dê desconto nem prometa o que não está na tabela: marque como "a confirmar".
Se faltar alguma informação, escreva “a confirmar”. Não invente.
```

**Cuidado:** Preço, prazo e desconto são decisão sua.

## Professor: uma aula, três níveis

```text
Leia o tema da aula na pasta escola.
Escreva em aula.md:
1. O plano dos 50 minutos, com o tempo de cada parte.
2. A mesma atividade em três níveis: para quem está começando, para quem já entende e para quem quer desafio. Com as respostas.
3. Quatro critérios simples para corrigir.
Use a receita da confeitaria nos exercícios.
Se faltar alguma informação, escreva “a confirmar”. Não invente.
```

**Cuidado:** Não envie nome nem nota de aluno.

## Advogado: o que mudou e ninguém avisou

```text
Compare as duas versões do contrato, na pasta contratos, e leia o recado do fornecedor.
Grave em comparacao.md:
1. Uma tabela com tudo o que mudou: como era e como ficou.
2. Quais mudanças o recado não avisou.
3. Os prazos que eu preciso pôr na agenda.
4. Perguntas para fazer antes de assinar.
Cite o número da cláusula em cada ponto. Não cite lei sem me avisar que eu preciso conferir.
Se faltar alguma informação, escreva “a confirmar”. Não invente.
```

**Cuidado:** Confira toda lei e decisão citada: a IA pode inventar.

## Dono de negócio: a semana resolvida na segunda-feira

```text
Use os arquivos da pasta loja.
Grave em semana.md:
1. A lista de compras da semana: some o que os pedidos gastam, desconte o estoque e mostre só o que falta.
2. O que fazer em cada dia, sabendo que o bolo é feito na véspera.
3. Uma resposta pronta para cada mensagem de cliente, usando só as informações da loja.
Faça as somas com um cálculo de verdade.
Se faltar alguma informação, escreva “a confirmar”. Não invente.
```

**Cuidado:** Leia antes de enviar, ainda mais quando o assunto é alergia.

# Parte 2: ensinar, combinar e conferir

## Criar o recado da pasta

```text
/init
```

O Claude lê a pasta e escreve a primeira versão do `CLAUDE.md`. Leia e corrija.

## Pôr a sua regra no recado

```text
Acrescente estas regras ao CLAUDE.md:
- O bolo é feito na véspera da entrega.
- Se faltar uma informação, pergunte ou escreva "a confirmar". Não invente.
- No fim, diga o que uma pessoa precisa conferir.
```

Troque a primeira linha pela regra que só você sabe no seu negócio.

## Combinar antes de fazer

```text
/plan Monte a compra e o que assar em cada dia da semana dos pedidos.
```

Leia o plano, corrija e só depois aprove.

## Fechar o mês com a receita e o conferente

```text
Feche o mês de novembro.
```

Funciona na pasta `pronto`, que já tem a receita `fechar-mes` e o ajudante `conferente`.

## Perguntar para outro programa

```text
Quanto tem de farinha no estoque agora?
```

Funciona na pasta `pronto`, que já tem o MCP de estoque. O Claude pede autorização antes de usar.
