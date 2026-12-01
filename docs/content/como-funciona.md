# Como funciona

Cada departamento da empresa é um plugin independente. A empresa instala apenas os departamentos que usa, e o Claude passa a seguir os processos descritos neles.

## As peças

| Peça | O que é | Exemplo |
|---|---|---|
| Plugin | O pacote de um departamento | `rt-finance` |
| Skill | O roteiro de uma tarefa: entradas, processo, regras, aprovação e casos de teste | `rt-finance:collections` |
| Roteador | A skill que escolhe qual outra skill atende o pedido | `rt-finance:router-finance` |
| Agente | Um papel especializado que reúne uma ou mais skills | `rt-lease-admin` |
| Comando | Um atalho acionado somente pela pessoa | `/rt-finance:rt-owner-payout` |
| Referência | O conteúdo da skill para um país | `brazil.md` |
| Problemas conhecidos | Correções que prevalecem sobre a referência | `known-issues.md` |
| Jurisdições | Regras por país compartilhadas pelos departamentos | `rt-jurisdictions:jurisdiction-lookup` |
| Script | Um cálculo ou registro feito por programa, e não estimado | `accounts_receivable.py` |
| Configuração da empresa | As perguntas sobre as decisões que as skills utilizam | `/rt-executive:company-setup` |
| Aviso de sessão | Lembrete de configuração pendente ao iniciar uma sessão no Cowork ou no Claude Code | `rt-executive` |
| Base de conhecimento | Documentos da empresa em um banco vetorial | `rt-knowledge` |
| Biblioteca de conteúdo | Versões, aprovações e publicações do marketing | `rt-marketing:content-production` |
| Ferramenta externa | Plataforma conectada pela empresa, por chave ou servidor MCP | `rt-marketing:tools-setup` |
| Coleta de mercado | Anúncios de leilões e imobiliárias em um banco de dados | `rt-property-management:market-data-collect` |

## O caminho de um pedido

1. **Pedido.** A pessoa descreve a tarefa em linguagem comum ou usa um comando.
2. **Skill.** O Claude carrega a skill correspondente. Se duas servirem, o roteador pergunta qual.
3. **País.** A jurisdição é identificada. Se não estiver clara, o Claude pergunta.
4. **Referência.** O Claude lê apenas a referência daquele país e os problemas conhecidos.
5. **Empresa.** O Claude consulta o `company-context.md` do projeto e pergunta o que falta.
6. **Documentos.** Se houver base de conhecimento e a tarefa depender da prática da empresa, busca os trechos e cita a origem.
7. **Entrega.** O resultado traz o que foi feito, os cálculos com suas entradas e as pendências.
8. **Aprovação.** A entrega indica quem precisa aprovar. A decisão é sempre de uma pessoa.

## Origem da informação

O pacote procura separar, em cada resposta, origens que têm pesos diferentes, nesta ordem:

| Tipo | Origem | Como tratar |
|---|---|---|
| Regra legal | Referência do país | Conferir na fonte oficial antes de decidir |
| Decisão da empresa | `company-context.md` confirmado | Vale como regra interna, dentro da lei |
| Documento da empresa | Base de conhecimento | Aprovados orientam; rascunhos apenas informam |
| Prática de mercado | Referência do país | Avaliar se vale para a sua praça |

## Arquivos no projeto da empresa

O pacote é instalado pela [tela de plugins do Claude](primeiros-passos.md#1-instalar-no-claude-ai-ou-no-aplicativo) ou pelo Claude Code. Os dados da empresa ficam na pasta de trabalho dela, fora dos plugins.

| Arquivo ou pasta | Conteúdo | Cuidado |
|---|---|---|
| `company-context.md` | Perfil, alçadas, taxas, políticas e tabela de confirmação | Nunca publicar |
| `company-templates/` | Modelos da empresa ou minutas aprovadas por ela | Usar cópias sem dados pessoais |
| `private/` | Documentos que não devem ser versionados | Manter fora do git |
| `private/knowledge/` | Configuração e texto dos [documentos indexados](base-de-conhecimento.md) | Contém o texto integral dos documentos |
| `private/market-data/` | Fontes, banco local e páginas pendentes da [coleta de mercado](coleta-de-mercado.md) | Dados de terceiros, não verificados |
| `marketing-content/` | Perfil da marca, regras, [peças de conteúdo](conteudo-e-marketing.md) e [ferramentas](ferramentas-de-marketing.md) | Pode conter endereços e campanhas não publicadas |

As autorizações para coletar sites, enviar dados a serviços externos e publicar ficam na pasta pessoal de cada usuário, em `.claude-rental-team`. Por isso precisam ser dadas em cada computador.

## Confirmação das decisões da empresa

O `company-context.md` tem uma tabela chamada `Setup status`. Um item só vale como regra da empresa quando está como `confirmed` e registra quem confirmou.

| Situação | Significado |
|---|---|
| `pending` | Ainda não respondido. O Claude pergunta ou marca a lacuna. |
| `confirmed` | Uma pessoa identificada afirmou que é a regra real. |
| `not-applicable` | Não se aplica à empresa, com o motivo registrado. |

Valores preenchidos como exemplo não se tornam regra apenas por estarem no arquivo. Isso vale especialmente para a matriz de alçadas e a régua de cobrança.

## Países

| Região | Idioma da referência | Observação |
|---|---|---|
| Brasil | Português | Inclui o piloto de locação, com modelos em rascunho e cálculos |
| Estados Unidos | Inglês | Regras estaduais apenas onde o arquivo as cita |
| Europa | Inglês | Foco em Portugal, Espanha, Alemanha e França |

O Claude responde no idioma de quem pergunta.
