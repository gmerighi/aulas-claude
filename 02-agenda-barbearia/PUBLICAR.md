# Publicar no Cloudflare, grátis

Publique só a pasta com a agenda vazia. Nunca a pasta do projeto inteira: nela estão a foto do caderno e os nomes dos clientes.

## Na mão, como na aula

1. Entre em https://dash.cloudflare.com e crie a sua conta grátis.
2. No menu, abra **Workers & Pages** e clique em **Create application**.
3. Embaixo, clique em **Continue to Pages**.
4. Em **Drag and drop your files**, clique em **Get started**.
5. Escolha o nome do projeto e clique em **Create project**. O nome aparece no endereço: `nome.pages.dev`.
6. Arraste a **pasta** `publicar`, e não o arquivo solto. No material pronto, ela se chama `3-publicar`.
7. Clique em **Deploy site**.

Para trocar a página depois: abra o projeto, clique em **Create deployment** e arraste a pasta nova.

## Com o Claude fazendo por você

O Cloudflare tem um conector oficial (MCP) que deixa o Claude mexer na sua conta.

1. No terminal, conecte:

```text
claude mcp add --transport http cloudflare https://mcp.cloudflare.com/mcp
```

2. Abra o Claude, digite `/mcp`, escolha `cloudflare` e entre na sua conta.
3. Peça:

```text
Publique a pasta publicar no Cloudflare, no plano grátis, com o nome minha-agenda.
Só essa pasta. Antes de publicar, me diga quais arquivos vão.
Como conferir: me passe o endereço e eu abro no celular.
```

O conector dá acesso à sua conta do Cloudflare: leia cada permissão antes de aceitar. Este caminho não aparece passo a passo na aula.

Documentação: https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/
