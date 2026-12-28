# Aula 3: entenda a IA e use no seu trabalho

Uma confeitaria inventada, a Ponto de Calda, com os papéis de verdade de um negócio: vaga, extrato, proposta, aula, contrato e pedidos.

▶️ **Parte 1, o que é IA e como usar no trabalho:** https://youtu.be/9gg1VdBuFPA

▶️ **Parte 2, Claude Code do zero:** https://youtu.be/ylfLEFeUnW0 (no ar em 29/12/2026, às 16h)

## Fazer junto com a aula

1. Abra o terminal dentro da pasta `comecar`.
2. Digite `claude` e aperte Enter.
3. Abra o [PEDIDOS.md](PEDIDOS.md) e cole um pedido por vez.

## Ver o resultado

As respostas que aparecem no vídeo estão em `pronto/respostas`. A sua vai sair um pouco diferente: a IA não escreve duas vezes igual.

## O que tem em cada pasta

| Onde | Para que serve |
|---|---|
| `comecar` | Só os papéis da confeitaria, para você preparar a pasta do zero |
| `pronto/CLAUDE.md` | O recado na parede: o que o Claude lê toda vez que começa |
| `pronto/.claude/skills` | As receitas: `conferir-extrato` e `fechar-mes` |
| `pronto/.claude/agents` | O ajudante `conferente`, que refaz as contas |
| `pronto/.claude/settings.json` | O hook, que chama o `diario.py` a cada arquivo gravado |
| `pronto/.mcp.json` e `pronto/mcp` | O MCP de estoque, que só lê |
| `pronto/respostas` | As respostas do vídeo |

Não achou a pasta `.claude`? O nome começa com ponto, e o computador esconde. No Mac, aperte Cmd + Shift + ponto. No Windows, marque "Itens ocultos" no menu Exibir.

## Antes de abrir a pasta `pronto`

- Ela roda dois programas pequenos no seu computador: `.claude/diario.py`, que anota os arquivos gravados em `diario.txt`, e `mcp/estoque.py`, que lê o estoque. Os dois são curtos: leia antes.
- Eles precisam do Python 3. No Windows, se der erro, troque `python3` por `python` no `.claude/settings.json` e no `.mcp.json`.

## Antes de usar de verdade

- Confira tudo antes de pagar, assinar, publicar ou enviar. No teste, uma das respostas deixou passar uma exigência que a lei não permite na vaga.
- Currículo, extrato e contrato têm dado de outras pessoas. Use só com autorização.
- A confeitaria, as pessoas, as empresas e os valores são inventados.
