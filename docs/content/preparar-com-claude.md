# Preparar com o Claude

Um arquivo de instruções para o Claude conferir o ambiente e preparar a pasta da empresa, no aplicativo para computador, antes da [configuração da empresa](primeiros-passos.md#2-configurar-a-empresa). Serve para qualquer pessoa que vá usar os plugins.

**[Baixar o arquivo de preparação](assets/preparacao-claude.txt)**

> **Ainda não testado no Cowork.** Confira o que o Claude informar. Os programas podem rodar em um ambiente isolado, com uma versão do Python diferente da instalada no computador.

> **Aviso de custos.** Usar o Claude consome o seu plano e pode gerar cobrança. Antes de anexar o arquivo, [defina um limite de gasto](primeiros-passos.md#custos-e-limite-de-gasto): somente o uso do plano, ou um teto como US$ 20 por mês.

## O que você faz

O Claude não clica nas telas do aplicativo por conta própria nesta preparação. Estes passos são seus:

1. Instale o aplicativo Claude para computador e entre com um plano pago.
2. Em **Customize**, **Plugins**, clique em **Add**, **Add marketplace** e **Add from a repository**, e informe `diegomarcello/claude-rental-team`.
3. Adicione `rt-executive`, `rt-jurisdictions` e os departamentos que usar.
4. Crie uma pasta para a empresa.
5. Abra o Cowork, selecione essa pasta e anexe o arquivo baixado.
6. Envie a mensagem abaixo e informe, quando perguntado, o limite de gasto que você configurou.

```
Siga as instruções do arquivo anexo para preparar a minha pasta.
```

## O que o Claude faz

| Etapa | O que ele confere ou prepara |
|---|---|
| Limite de gasto | Mostra o aviso de custos e pede a sua escolha antes de continuar. Ele não consegue conferir a configuração |
| Pasta | Se há uma pasta da empresa selecionada e se já existe um `company-context.md` |
| Plugins | Quais estão disponíveis e quais faltam para o seu tipo de operação |
| Python | Se a versão atende aos programas |
| Cálculo | Um teste com dados fictícios, se o `rt-finance` estiver instalado |
| Proteção dos dados | As linhas do `.gitignore`, com a sua autorização |
| Resumo | O que está pronto, o que falta e o próximo passo |

As instruções mandam o Claude pedir autorização antes de criar ou alterar arquivos, não instalar programas e não pedir senhas, chaves ou dados pessoais. São instruções ao modelo: leia os pedidos de permissão do aplicativo antes de aceitar.

## Conferir o teste

No teste de cálculo, com aluguel de R$ 2.500,00 e dez dias de atraso, o resultado esperado é **R$ 2.558,33**. O Claude deve mostrar a saída do programa. Se ele apresentar o valor sem executar o programa, considere o teste não realizado.

## Depois da preparação

```
/rt-executive:company-setup
```

A configuração pergunta pelas decisões da empresa. Veja os itens em [Primeiros passos](primeiros-passos.md#2-configurar-a-empresa).
