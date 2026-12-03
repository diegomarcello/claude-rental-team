# Primeiros passos

A instalação é feita na tela de plugins do Claude. Em seguida, a empresa registra suas próprias decisões antes do primeiro uso real.

## Requisitos

- Um plano pago do Claude, no claude.ai ou no aplicativo para computador. O [Claude Code](#alternativa-claude-code) é a alternativa.
- Para os arquivos e programas da empresa: uma pasta de trabalho, separada deste repositório, aberta no Cowork ou no Claude Code.
- `python3` 3.12 ou mais recente no computador, para o aviso de configuração, os cálculos, os documentos, o marketing e a coleta de mercado. Os programas recusam versões anteriores. A [coleta de mercado](coleta-de-mercado.md#como-o-site-e-acessado) exige a 3.14.5 ou mais recente, ou a partir da 3.13.14.

| Opcional | Quando é preciso |
|---|---|
| ChromaDB ou conta no Pinecone | Para indexar [documentos da empresa](base-de-conhecimento.md) |
| Ollama ou serviço de vetorização | Para transformar os documentos em vetores |
| Pacote `pypdf` | Para ler arquivos PDF |
| Contas e chaves das plataformas | Para as [ferramentas externas](ferramentas-de-marketing.md) |
| MongoDB ou Supabase | Para copiar a [coleta de mercado](coleta-de-mercado.md) para um banco próprio |

## Custos e limite de gasto

> **Aviso.** Usar o Claude e os plugins consome o uso do seu plano e pode gerar cobrança. O claude-rental-team não controla nem acompanha gastos, e instruções dadas ao Claude não funcionam como limite. A responsabilidade pelas cobranças é de quem usa. Defina o limite antes do primeiro uso.

| Escolha | Como configurar em Pro ou Max | O que acontece |
|---|---|---|
| Somente o plano (recomendada) | Em [Settings, Usage](https://claude.ai/settings/usage), manter **Usage credits** desligado | Sem cobrança além da assinatura; no limite do plano, é preciso aguardar a renovação |
| Teto mensal, como US$ 20 | Na mesma tela, ligar **Usage credits**, usar **Adjust limit** para definir o limite mensal e manter a recarga automática (auto-reload) desligada | O uso acima do plano é descontado de créditos comprados, até o limite ou o saldo |

| Situação | O que fazer |
|---|---|
| Team ou Enterprise | O responsável pela organização define em [Organization settings, Usage](https://claude.ai/admin-settings/usage). O limite pode ser ultrapassado em um pequeno valor. Em Enterprise cobrado por uso, os créditos não se aplicam |
| Claude Code com `ANTHROPIC_API_KEY` | O uso pode ser cobrado pela API em vez do plano. Conferir com `/status`; para usar o plano, remover a variável. O limite da API é definido em [Spend limits](https://platform.claude.com/settings/spend-limits) |
| Serviços externos | Vetorização de documentos, Pinecone, Supabase, MongoDB e anúncios pagos são cobrados pelos fornecedores. Definir o limite em cada um |

Tarefas longas, agentes, envio de muitos documentos e coletas agendadas consomem mais. Os nomes das telas seguem a documentação da Anthropic consultada em dezembro de 2026.

## 1. Instalar no claude.ai ou no aplicativo

1. Abra **Customize** na barra lateral e depois **Plugins** (ou acesse [claude.ai/customize/plugins](https://claude.ai/customize/plugins)).
2. Clique em **Add**, **Add marketplace** e **Add from a repository**.
3. Informe `diegomarcello/claude-rental-team`.
4. Adicione primeiro `rt-executive` (direção) e `rt-jurisdictions` (jurisdições), porque os demais se apoiam neles.
5. Adicione os departamentos do seu tipo de operação.
6. Abra uma conversa nova e digite `/` para ver as skills instaladas.

> **Não digite `/plugin` nem peça ao Claude que instale o repositório.** Nenhum dos dois instala.

| Operação | Plugins adicionais |
|---|---|
| Administração de locação | `rt-property-management`, `rt-finance`, `rt-legal`, `rt-marketing`, `rt-pre-sales` |
| Venda e corretagem | `rt-marketing`, `rt-pre-sales`, `rt-sales`, `rt-appraisal`, `rt-legal`, `rt-finance`, `rt-post-sales` |
| Compra, reforma e revenda | `rt-acquisitions`, `rt-appraisal`, `rt-legal`, `rt-renovation`, `rt-procurement`, `rt-marketing`, `rt-finance` |

Para indexar documentos próprios, acrescente `rt-knowledge`. Para a [coleta de mercado](coleta-de-mercado.md), acrescente `rt-property-management`. A lista completa está em [Departamentos](departamentos.md).

### O que funciona em cada lugar

| Parte | Conversa | Cowork |
|---|---|---|
| Skills e comandos | Sim | Sim |
| Agentes e aviso de configuração | Não | Sim, segundo a Anthropic |
| Arquivos da empresa: configuração, biblioteca de conteúdo e dados de mercado | Sem pasta de trabalho | Na pasta da empresa |
| Programas, como os cálculos | Não testado | Não testado |

Não confie em um cálculo que o programa não executou.

Com este repositório, foi testada a adição do catálogo nessa tela. Salvo o que a [revisão de conteúdo](https://github.com/diegomarcello/claude-rental-team/blob/main/CONTENT-REVIEW.md) registra como testado, os demais passos desta página seguem a documentação da Anthropic consultada em dezembro de 2026; os nomes dos botões podem mudar.

## 2. Configurar a empresa

Antes, se quiser, deixe o Claude conferir o ambiente e preparar a pasta com o [arquivo de preparação](preparar-com-claude.md).

Abra a pasta da empresa no Cowork (aplicativo para computador) ou no Claude Code e execute:

```
/rt-executive:company-setup
```

Em qualquer momento, `/rt-executive:rt-guide` explica os plugins, recomenda uma skill ou um comando para a tarefa e mostra quais itens da configuração estão pendentes. Não altera nada.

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

> **Quando o aviso aparece.** A instalação não executa nenhuma etapa. O `rt-executive` mostra um lembrete na primeira sessão depois de instalado e volta a mostrá-lo enquanto o `company-context.md` do projeto tiver pendências, no Cowork e no Claude Code. As skills de locação também perguntam o que precisam no momento do uso.

## 3. Proteger os dados

Se a pasta da empresa for um repositório git, inclua no arquivo `.gitignore`:

```
/company-context.md
/private/
```

Avalie também se `company-templates/` e `marketing-content/` devem ficar fora do repositório. Chaves de acesso são definidas como variáveis de ambiente e nunca digitadas na conversa.

## 4. Conferir

- Confirme que os departamentos aparecem como instalados na tela **Customize**, **Plugins**. No Claude Code, use `claude plugin list`.
- Abra o `company-context.md` e revise a tabela `Setup status`.
- Faça um pedido de teste com dados fictícios, como os de [Uso no dia a dia](dia-a-dia.md).

## Compartilhar com outras pessoas

O repositório é público. Outra pessoa não precisa de convite, de conta no GitHub nem de acesso à sua conta do Claude: envie a ela o endereço desta página ou do [repositório](https://github.com/diegomarcello/claude-rental-team).

| Situação | O que fazer |
|---|---|
| Uma pessoa, na própria conta | Os [passos de instalação](#1-instalar-no-claude-ai-ou-no-aplicativo) |
| Membro de uma organização Team ou Enterprise | Os mesmos passos, [se a organização permitir](#membros-de-team-e-enterprise) |
| Responsável que vai liberar para a organização | [Distribuir para a organização](#distribuir-para-a-organizacao) |
| Equipe que usa o mesmo repositório da empresa no Claude Code | [Compartilhar pelo projeto](#compartilhar-pelo-projeto-no-claude-code) |

- Cada pessoa instala na própria conta. A sua instalação não chega a mais ninguém.
- Instalar não compartilha dados da empresa. O `company-context.md`, a pasta `private/`, os modelos e o conteúdo ficam na sua pasta de trabalho. Compartilhe apenas por um canal privado escolhido pela empresa.
- Chaves de acesso e permissões que enviam dados para fora são configuradas em cada computador.

### Membros de Team e Enterprise

Adicione o catálogo você mesmo, como na [instalação](#1-instalar-no-claude-ai-ou-no-aplicativo). Se as opções não aparecerem ou o repositório for recusado, peça a um responsável pela organização que confira:

| Configuração | Efeito |
|---|---|
| Skills | Precisam estar ligadas para usar plugins |
| **User-created skills**, na aba **Policy** | Desligada, os membros não adicionam catálogos nem enviam plugins |
| Listas de catálogos nas configurações gerenciadas do Claude Code (`strictKnownMarketplaces`, `blockedMarketplaces`) | Recusam repositórios não permitidos |

### Distribuir para a organização

Para os planos Team e Enterprise. Exige o papel Owner ou Primary Owner (no Enterprise, também um papel personalizado que administre as bibliotecas da organização), com Cowork e Skills ligados.

Um catálogo de organização não pode ser sincronizado de um repositório público. Faça uma cópia privada: crie um repositório privado vazio na organização do GitHub (um fork de repositório público continua público) e execute:

```
git clone -c core.longpaths=true https://github.com/diegomarcello/claude-rental-team.git
cd claude-rental-team
git remote rename origin upstream
git remote add origin https://github.com/YOUR-ORG/claude-rental-team.git
git push -u origin main
```

1. Abra **Organization settings**, **Plugins & skills** e a aba **Marketplaces**.
2. Selecione **Add** (**Add plugins** em algumas versões) e depois **Sync from GitHub**.
3. Conecte o GitHub e, se pedido, instale o Claude GitHub App no repositório privado.
4. Informe `YOUR-ORG/claude-rental-team`, escolha o **Default access** e clique em **Create**.
5. Para mudar um plugin, use a aba **Inventory**, o menu da linha e **Default access**.

| Default access | Os membros |
|---|---|
| **Required** | Têm o plugin e não podem desligar |
| **Installed by default** | Têm o plugin e podem desligar |
| **Available to install** | Encontram em **Customize**, **Plugins** e adicionam |
| **Not available** | Não veem o plugin |

Libere `rt-executive` e `rt-jurisdictions` para todos que receberem outro departamento.

Para entregar uma versão nova, atualize a cópia privada e confira se o catálogo sincronizou; se não, use **Re-sync** na aba **Marketplaces**:

```
git pull upstream main
git push origin main
```

Sem um repositório privado, o responsável pode enviar um `.zip` de cada pasta de plugin (**Add** e depois **Upload a plugin**) e repetir o envio a cada versão nova.

## Alternativa: Claude Code

Use no lugar da tela Customize se você trabalha no Claude Code.

### Terminal

```
claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git
claude plugin install rt-executive@claude-rental-team
claude plugin install rt-jurisdictions@claude-rental-team
claude plugin list
```

Instale cada departamento com o mesmo comando e o nome do plugin. Dentro de uma sessão do Claude Code no terminal, os equivalentes são `/plugin marketplace add` e `/plugin install`.

Use o endereço completo. A forma curta `diegomarcello/claude-rental-team` pode fazer o Claude Code baixar por SSH, o que falha em um computador sem chave SSH do GitHub. É preciso ter o Git. Para usar uma cópia local, informe o caminho da pasta no lugar do endereço.

### Outros aplicativos do Claude Code

| Aplicativo | Como instalar |
|---|---|
| Extensão do VS Code | Digitar `/plugins`, adicionar `https://github.com/diegomarcello/claude-rental-team.git` na aba **Marketplaces** e instalar na aba **Plugins** |
| Aplicativo para computador, aba Code | Adicionar o catálogo uma vez com o comando de terminal, clicar em **+** ao lado da caixa de mensagem e selecionar **Add plugins** (ou **Plugins**). Não disponível em sessões WSL; em sessões SSH, os avisos automáticos podem não rodar |
| Claude Code na web | Adicionar os plugins na [tela Customize](#1-instalar-no-claude-ai-ou-no-aplicativo) e abrir uma sessão nova. Os plugins instalados no computador não são levados para lá |

### Compartilhar pelo projeto no Claude Code

Para uma equipe que trabalha no mesmo repositório da empresa. Nesse repositório, execute:

```
claude plugin marketplace add https://github.com/diegomarcello/claude-rental-team.git --scope project
claude plugin install rt-executive@claude-rental-team --scope project
claude plugin install rt-jurisdictions@claude-rental-team --scope project
```

Acrescente os outros departamentos da mesma forma. Os comandos gravam o arquivo `.claude/settings.json`; inclua-o no git:

```
{
  "enabledPlugins": {
    "rt-executive@claude-rental-team": true,
    "rt-jurisdictions@claude-rental-team": true
  },
  "extraKnownMarketplaces": {
    "claude-rental-team": {
      "source": {
        "source": "git",
        "url": "https://github.com/diegomarcello/claude-rental-team.git"
      }
    }
  }
}
```

Depois, cada colega:

1. Abre o repositório no Claude Code e aceita a pergunta de confiança na pasta, o que registra o catálogo.
2. Executa `claude plugin install <plugin>@claude-rental-team --scope project` para cada plugin listado. O arquivo sozinho não instala.

Sessões na nuvem não adicionam um catálogo listado apenas nesse arquivo.

Como alternativa, o responsável pela organização coloca as mesmas duas chaves em **Organization settings**, **Claude Code**, **Managed settings**, e o Claude Code registra o catálogo e instala os plugins na próxima sessão de cada membro.

## Problemas comuns

| Sintoma | O que fazer |
|---|---|
| Mensagem de que `/plugin` não está disponível | Não digite o comando nem peça ao Claude que instale. Use a [tela Customize](#1-instalar-no-claude-ai-ou-no-aplicativo) |
| A página **Plugins** não aparece | Plugins exigem plano pago |
| A opção **Add marketplace** não aparece, ou o repositório é recusado | Em uma organização, ver [membros de Team e Enterprise](#membros-de-team-e-enterprise) |
| Claude Code: "SSH authentication failed" ou "Permission denied (publickey)" | Adicionar o catálogo com o endereço completo, `https://github.com/diegomarcello/claude-rental-team.git` |
| Claude Code: "Filename too long" ao adicionar o catálogo (Windows) | Executar `git config --global core.longpaths true` e adicionar de novo |
| Claude Code: "Plugin not found in marketplace" | Conferir com `claude plugin marketplace list`. Se `claude-rental-team` não aparecer, a adição falhou; se aparecer, atualizar o catálogo |
| "`python3` não é reconhecido" (Windows) | Instalar o Python 3.12 ou mais recente e garantir que o comando `python3` funcione em um terminal novo |
| Mensagem "Python 3.12 or newer is required" | Conferir com `python3 --version` e instalar uma versão mais nova. O `python3` que acompanha o macOS pode ser antigo. Se a base de conhecimento foi configurada com a versão antiga, apagar `private/knowledge/venv` e refazer a configuração |
| Mensagem "collecting needs Python" | O Python encontrado ignora regras do `robots.txt`. Instalar a versão 3.14.5 ou mais recente, ou a partir da 3.13.14 na série 3.13 |
| O aviso de configuração não aparece | Conferir se `rt-executive` está instalado e se `python3` funciona, e abrir nova sessão |
| Falha de certificado no macOS, com Python do python.org | Executar **Install Certificates.command** na pasta do Python em Aplicativos. Nunca desativar a verificação |
| Um PDF não é lido | Instalar `pypdf`; documentos digitalizados precisam de reconhecimento de texto |

## Atualizações

Na tela **Customize**, use **Check for updates** no catálogo ou ligue **Sync automatically**. Um plugin é atualizado quando a versão dele muda. Os arquivos da empresa ficam na pasta de trabalho e não são substituídos.

No Claude Code:

```
claude plugin marketplace update claude-rental-team
claude plugin update rt-executive@claude-rental-team
```

Repita o segundo comando para cada plugin instalado e reinicie a sessão. A atualização automática fica desligada para este catálogo, a menos que você a ligue em `/plugin`.
