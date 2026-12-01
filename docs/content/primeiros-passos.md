# Primeiros passos

A instalação depende de onde você usa o Claude. Em seguida, a empresa registra suas próprias decisões antes do primeiro uso real.

## Requisitos

- Claude Code instalado e autenticado, ou um plano pago do Claude para o Cowork e o claude.ai.
- Git no computador, para o Claude Code baixar o repositório.
- `python3` 3.12 ou mais recente no computador, para o aviso de configuração, os cálculos, os documentos, o marketing e a coleta de mercado. Os programas recusam versões anteriores. A [coleta de mercado](coleta-de-mercado.md#como-o-site-e-acessado) exige a 3.14.5 ou mais recente, ou a partir da 3.13.14.
- Uma pasta de trabalho da empresa, separada deste repositório.

| Opcional | Quando é preciso |
|---|---|
| ChromaDB ou conta no Pinecone | Para indexar [documentos da empresa](base-de-conhecimento.md) |
| Ollama ou serviço de vetorização | Para transformar os documentos em vetores |
| Pacote `pypdf` | Para ler arquivos PDF |
| Contas e chaves das plataformas | Para as [ferramentas externas](ferramentas-de-marketing.md) |
| MongoDB ou Supabase | Para copiar a [coleta de mercado](coleta-de-mercado.md) para um banco próprio |

## 1. Escolher onde usar

O repositório é público: [github.com/diegomarcello/claude-rental-team](https://github.com/diegomarcello/claude-rental-team). O catálogo se chama `claude-rental-team`.

> **Se aparecer que o comando `/plugin` não está disponível** nesta sessão ou ambiente, nada foi instalado. `/plugin` é um comando do Claude Code: siga o caminho do seu aplicativo. Pedir ao Claude na conversa que instale o repositório também não instala.

| Onde | Como instalar | O que esperar |
|---|---|---|
| [Claude Code no terminal](#claude-code-no-terminal) | `/plugin` ou `claude plugin` | Todos os componentes |
| [Extensão do VS Code](#extensao-do-vs-code) | `/plugins` | Claude Code |
| [Aplicativo para computador, aba Code](#aplicativo-para-computador-aba-code) | Terminal uma vez, depois o menu **+** | Sessões locais; não vale para WSL nem sessões na nuvem |
| [Cowork](#cowork-e-conversa-no-claude-ai) | Tela **Customize** | Plano pago; os programas não foram testados ali |
| [Conversa no claude.ai](#cowork-e-conversa-no-claude-ai) | Tela **Customize** | Plano pago; apenas skills e comandos, sem agentes nem avisos automáticos |
| [Claude Code na web](#claude-code-na-web) | Conta do claude.ai | Plugins da conta, em sessões novas |

Com este repositório, foi testado apenas adicionar o catálogo e instalar com `claude plugin` no terminal. Os demais caminhos seguem a documentação da Anthropic consultada em dezembro de 2026; os nomes dos botões podem mudar.

## 2. Instalar os plugins

Instale primeiro a direção (`rt-executive`) e as jurisdições (`rt-jurisdictions`), porque os demais se apoiam nelas. Depois, instale os departamentos do seu tipo de operação.

| Operação | Plugins adicionais |
|---|---|
| Administração de locação | `rt-property-management`, `rt-finance`, `rt-legal`, `rt-marketing`, `rt-pre-sales` |
| Venda e corretagem | `rt-marketing`, `rt-pre-sales`, `rt-sales`, `rt-appraisal`, `rt-legal`, `rt-finance`, `rt-post-sales` |
| Compra, reforma e revenda | `rt-acquisitions`, `rt-appraisal`, `rt-legal`, `rt-renovation`, `rt-procurement`, `rt-marketing`, `rt-finance` |

Para indexar documentos próprios, acrescente `rt-knowledge`. Para a [coleta de mercado](coleta-de-mercado.md), acrescente `rt-property-management`. A lista completa está em [Departamentos](departamentos.md).

### Claude Code no terminal

Abra o Claude Code na pasta da empresa e adicione o catálogo:

```
/plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
```

Use o endereço completo. A forma curta `diegomarcello/claude-rental-team` pode fazer o Claude Code baixar por SSH, o que falha em um computador sem chave SSH do GitHub.

Instale os dois plugins de base:

```
/plugin install rt-executive@claude-rental-team
/plugin install rt-jurisdictions@claude-rental-team
```

Cada departamento é instalado com o mesmo formato:

```
/plugin install rt-property-management@claude-rental-team
/plugin install rt-finance@claude-rental-team
/plugin install rt-legal@claude-rental-team
```

Versões recentes abrem o painel do plugin a cada instalação, para conferir e escolher o escopo. Se o Claude Code pedir, reinicie a sessão.

Os mesmos passos funcionam no terminal do sistema, fora do Claude Code:

```
claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
claude plugin install rt-executive@claude-rental-team
claude plugin install rt-jurisdictions@claude-rental-team
claude plugin list
```

### Extensão do VS Code

1. Digite `/plugins` na caixa de mensagem para abrir **Manage plugins**.
2. Na aba **Marketplaces**, informe `https://github.com/diegomarcello/claude-rental-team.git` e adicione.
3. Na aba **Plugins**, procure `rt-executive`, clique em **Install** e escolha o escopo.
4. Repita para `rt-jurisdictions` e os departamentos que usar.

### Aplicativo para computador, aba Code

1. Adicione o catálogo uma vez, no terminal do sistema (exige o comando `claude`): `claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git`
2. Em uma sessão local, clique em **+** ao lado da caixa de mensagem e selecione **Add plugins**. Conforme a versão, é **Plugins** e depois **Browse plugins** ou **Manage plugins**.
3. Selecione cada plugin e escolha o escopo.

Plugins não ficam disponíveis em sessões WSL. Em sessões SSH, os avisos automáticos podem não rodar.

### Cowork e conversa no claude.ai

1. Abra **Customize** na barra lateral e depois **Plugins**.
2. Clique em **Add**, **Add marketplace** e **Add from a repository**.
3. Informe `diegomarcello/claude-rental-team`.
4. Instale `rt-executive`, `rt-jurisdictions` e os departamentos que usar.

| Limite | Detalhe |
|---|---|
| Conversa | Agentes e avisos automáticos não rodam, inclusive o lembrete de configuração |
| Arquivos da empresa | A configuração, a biblioteca de conteúdo e os dados de mercado são arquivos em uma pasta de trabalho. Use o Claude Code ou o Cowork com a pasta da empresa |
| Programas | Não testados no Cowork nem na conversa. Não confie em um cálculo que o programa não executou |
| Distribuição para a organização | Sincronizar um catálogo para toda a organização exige um repositório privado ou interno, ou seja, uma cópia privada deste |

### Claude Code na web

O comando `/plugin` não instala plugins em uma sessão na nuvem. Adicione o catálogo e os plugins à sua conta em [claude.ai/customize/plugins](https://claude.ai/customize/plugins) e abra uma sessão nova. Os plugins instalados no seu computador não são levados para lá, e um catálogo listado apenas no `.claude/settings.json` do repositório não é adicionado.

## 3. Configurar a empresa

```
/rt-executive:company-setup
```

A configuração pergunta, um bloco por vez. Os quatro últimos itens são opcionais e dependem dos plugins correspondentes.

| Item | O que informar |
|---|---|
| Contexto da empresa | Identificação, praças, linhas de negócio, responsáveis, taxas, garantias, prazos e sistemas |
| Alçadas de aprovação | Cada linha da matriz: operação, limite, quem solicita, quem aprova e evidência |
| Régua de cobrança | Dias, ação, canal, responsável, aprovador e prazo de aviso ao garantidor |
| Modelos de locação | Notificação de cobrança, aging de recebíveis, resumo do contrato, registro de vistoria e ficha do pretendente |
| Documentos da empresa | Práticas jurídicas, pareceres, modelos, políticas e procedimentos para a [base de conhecimento](base-de-conhecimento.md) |
| Marca e conteúdo | Perfil da marca, textos obrigatórios, termos vetados, prazos de revisão e materiais de [marketing](conteudo-e-marketing.md) |
| Ferramentas externas | Quais [ferramentas de marketing](ferramentas-de-marketing.md) conectar e o que cada uma pode fazer |
| Coleta de mercado | Se haverá [coleta em sites](coleta-de-mercado.md) de leilões e imobiliárias, e onde guardar |

Para cada modelo de locação, é possível indicar um documento próprio sem dados pessoais, pedir uma minuta para revisão, deixar para depois ou marcar que não se aplica. Responder "depois" é sempre permitido: o item fica pendente.

> **Quando o aviso aparece.** O Claude Code não executa nada durante a instalação. O `rt-executive` mostra um lembrete na primeira sessão depois de instalado e volta a mostrá-lo enquanto o `company-context.md` do projeto tiver pendências. As skills de locação também perguntam o que precisam no momento do uso.

## 4. Proteger os dados

Se a pasta da empresa for um repositório git, inclua no arquivo `.gitignore`:

```
/company-context.md
/private/
```

Avalie também se `company-templates/` e `marketing-content/` devem ficar fora do repositório. Chaves de acesso são definidas como variáveis de ambiente e nunca digitadas na conversa.

## 5. Conferir

- Confirme que os departamentos aparecem como instalados: `/plugin` no terminal, `/plugins` no VS Code ou a tela de plugins do aplicativo.
- Abra o `company-context.md` e revise a tabela `Setup status`.
- Faça um pedido de teste com dados fictícios, como os de [Uso no dia a dia](dia-a-dia.md).

## Problemas comuns

| Sintoma | O que fazer |
|---|---|
| Mensagem de que `/plugin` não está disponível | O comando não roda nesse aplicativo. Ver [onde usar](#1-escolher-onde-usar) |
| "SSH authentication failed" ou "Permission denied (publickey)" | Adicionar o catálogo com o endereço completo, `https://github.com/diegomarcello/claude-rental-team.git` |
| "Filename too long" ao adicionar o catálogo (Windows) | Executar `git config --global core.longpaths true` e adicionar de novo |
| "Plugin not found in marketplace" | Conferir com `claude plugin marketplace list`. Se `claude-rental-team` não aparecer, a adição falhou; se aparecer, atualizar o catálogo |
| "`python3` não é reconhecido" (Windows) | Instalar o Python 3.12 ou mais recente e garantir que o comando `python3` funcione em um terminal novo |
| Mensagem "Python 3.12 or newer is required" | Conferir com `python3 --version` e instalar uma versão mais nova. O `python3` que acompanha o macOS pode ser antigo. Se a base de conhecimento foi configurada com a versão antiga, apagar `private/knowledge/venv` e refazer a configuração |
| Mensagem "collecting needs Python" | O Python encontrado ignora regras do `robots.txt`. Instalar a versão 3.14.5 ou mais recente, ou a partir da 3.13.14 na série 3.13 |
| O aviso de configuração não aparece | Conferir se `rt-executive` está instalado e se `python3` funciona, e abrir nova sessão |
| Falha de certificado no macOS, com Python do python.org | Executar **Install Certificates.command** na pasta do Python em Aplicativos. Nunca desativar a verificação |
| Um PDF não é lido | Instalar `pypdf`; documentos digitalizados precisam de reconhecimento de texto |

## Atualizações

No Claude Code:

```
claude plugin marketplace update claude-rental-team
claude plugin update rt-executive@claude-rental-team
```

Repita o segundo comando para cada plugin instalado, ou use o menu `/plugin`, e reinicie a sessão. Um plugin é atualizado quando a versão dele muda. A atualização automática fica desligada para este catálogo, a menos que você a ligue em `/plugin`. No Cowork e no claude.ai, use **Check for updates** no catálogo ou ligue **Sync automatically**. Os arquivos da empresa ficam na pasta de trabalho e não são substituídos.
