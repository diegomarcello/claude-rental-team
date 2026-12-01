# Primeiros passos

A instalação é feita dentro do Claude Code. Em seguida, a empresa registra suas próprias decisões antes do primeiro uso real.

## Requisitos

- Claude Code instalado e autenticado.
- `python3` 3.12 ou mais recente no computador, para o aviso de configuração, os cálculos, os documentos, o marketing e a coleta de mercado. Os programas recusam versões anteriores. A [coleta de mercado](coleta-de-mercado.md#como-o-site-e-acessado) exige a 3.14.5 ou mais recente, ou a partir da 3.13.14.
- Uma pasta de trabalho da empresa, separada deste repositório.

| Opcional | Quando é preciso |
|---|---|
| ChromaDB ou conta no Pinecone | Para indexar [documentos da empresa](base-de-conhecimento.md) |
| Ollama ou serviço de vetorização | Para transformar os documentos em vetores |
| Pacote `pypdf` | Para ler arquivos PDF |
| Contas e chaves das plataformas | Para as [ferramentas externas](ferramentas-de-marketing.md) |
| MongoDB ou Supabase | Para copiar a [coleta de mercado](coleta-de-mercado.md) para um banco próprio |

## 1. Adicionar o catálogo

Abra o Claude Code na pasta da empresa e execute:

```
/plugin marketplace add diegomarcello/claude-rental-team
```

## 2. Instalar os plugins

Instale primeiro a direção e as jurisdições, porque os demais se apoiam nelas:

```
/plugin install rt-executive@claude-rental-team
/plugin install rt-jurisdictions@claude-rental-team
```

Depois, instale os departamentos do seu tipo de operação.

| Operação | Plugins adicionais |
|---|---|
| Administração de locação | `rt-property-management`, `rt-finance`, `rt-legal`, `rt-marketing`, `rt-pre-sales` |
| Venda e corretagem | `rt-marketing`, `rt-pre-sales`, `rt-sales`, `rt-appraisal`, `rt-legal`, `rt-finance`, `rt-post-sales` |
| Compra, reforma e revenda | `rt-acquisitions`, `rt-appraisal`, `rt-legal`, `rt-renovation`, `rt-procurement`, `rt-marketing`, `rt-finance` |

Para indexar documentos próprios, acrescente `rt-knowledge`. Para a [coleta de mercado](coleta-de-mercado.md), acrescente `rt-property-management`.

Cada departamento é instalado com o mesmo formato:

```
/plugin install rt-property-management@claude-rental-team
/plugin install rt-finance@claude-rental-team
/plugin install rt-legal@claude-rental-team
```

A lista completa está em [Departamentos](departamentos.md). Se o Claude Code pedir, reinicie a sessão para carregar os plugins.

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

- Execute `/plugin` e confirme que os departamentos aparecem como instalados.
- Abra o `company-context.md` e revise a tabela `Setup status`.
- Faça um pedido de teste com dados fictícios, como os de [Uso no dia a dia](dia-a-dia.md).

## Problemas comuns

| Sintoma | O que fazer |
|---|---|
| Mensagem "Python 3.12 or newer is required" | Conferir com `python3 --version` e instalar uma versão mais nova. O `python3` que acompanha o macOS pode ser antigo. Se a base de conhecimento foi configurada com a versão antiga, apagar `private/knowledge/venv` e refazer a configuração |
| Mensagem "collecting needs Python" | O Python encontrado ignora regras do `robots.txt`. Instalar a versão 3.14.5 ou mais recente, ou a partir da 3.13.14 na série 3.13 |
| O aviso de configuração não aparece | Conferir se `rt-executive` está instalado e se `python3` funciona, e abrir nova sessão |
| Falha de certificado no macOS, com Python do python.org | Executar **Install Certificates.command** na pasta do Python em Aplicativos. Nunca desativar a verificação |
| Um PDF não é lido | Instalar `pypdf`; documentos digitalizados precisam de reconhecimento de texto |

## Atualizações

```
/plugin marketplace update claude-rental-team
```

Depois, atualize os plugins instalados pelo menu `/plugin`. Os arquivos da empresa ficam na pasta de trabalho e não são substituídos.
