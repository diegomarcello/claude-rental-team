# Visão geral

O claude-rental-team é um conjunto de plugins para o Claude que organiza o trabalho de uma empresa imobiliária: compra, avaliação, venda, reforma e administração de imóveis, com as áreas de apoio. O conteúdo cobre Brasil, Estados Unidos e Europa. A empresa pode acrescentar os próprios documentos, organizar o conteúdo de marketing, conectar ferramentas externas e coletar anúncios do mercado.

{{numeros}}

> **Versão em rascunho.** O conteúdo ainda não passou por revisão profissional assinada. Nada aqui constitui parecer jurídico, tributário ou de avaliação. Antes de usar, leia [Governança e limites](governanca.md).

## Para quem é

| Perfil | O que encontra no pacote |
|---|---|
| Direção | Matriz de alçadas, indicadores e planejamento |
| Locação e administração | Análise de pretendentes, contratos, vistorias, reajustes e manutenção |
| Financeiro | Cobrança, contas a receber e a pagar, repasses, caixa e fechamento |
| Jurídico | Contratos, due diligence, despejo, privacidade e prevenção à lavagem de dinheiro |
| Comercial e marketing | Campanhas, anúncios, revisão e manutenção de conteúdo, qualificação de leads, propostas e fechamento |
| Aquisições, avaliação e obras | Triagem, viabilidade, métodos de avaliação, escopo, orçamento e cronograma |

## O que o pacote faz

- Orienta o Claude a seguir um processo definido para cada tarefa, com entradas obrigatórias, regras e pontos de aprovação.
- Aplica a referência do país informado e as correções já registradas sobre ela.
- Pergunta pelas decisões da empresa que ainda não foram confirmadas.
- Prepara minutas, listas de verificação, quadros e cálculos para decisão humana.
- Consulta documentos da própria empresa, quando ela os indexa.
- Acompanha cada peça de conteúdo da redação à retirada.

## O que o pacote não faz

- Não aprova, assina, paga nem protocola, e não publica ou envia comunicações por conta própria.
- Não substitui advogado, contador, engenheiro ou avaliador habilitado.
- Não coleta sites sem aprovação de uma pessoa, nem contorna bloqueios.
- Não se conecta a nenhum serviço sem configuração e autorização, e não traz integração pronta com bancos, sistemas de gestão ou portais imobiliários. A coleta de mercado lê páginas de fontes aprovadas, com regras definidas para cada site.
- Não inventa alçadas, taxas ou políticas que a empresa não definiu.

## Recursos opcionais

| Recurso | Para que serve | Página |
|---|---|---|
| Documentos da empresa | Indexar práticas jurídicas, modelos e políticas em um banco vetorial | [Documentos da empresa](base-de-conhecimento.md) |
| Conteúdo e marketing | Registrar a marca, aprovar textos e manter o que está publicado | [Conteúdo e marketing](conteudo-e-marketing.md) |
| Ferramentas externas | Conectar Meta, Google Analytics, Google Ads e outras | [Ferramentas externas](ferramentas-de-marketing.md) |
| Coleta de mercado | Reunir imóveis de sites de leilões e imobiliárias em um banco de dados | [Coleta de mercado](coleta-de-mercado.md) |

## Por onde começar

1. [Como funciona](como-funciona.md): as peças do pacote e o caminho de um pedido.
2. [Primeiros passos](primeiros-passos.md): instalação e configuração da empresa.
3. [Preparar com o Claude](preparar-com-claude.md): um arquivo para o Claude conferir o ambiente e a pasta.
4. [Uso no dia a dia](dia-a-dia.md): rotinas, exemplos de pedidos e cálculos.
5. [Fluxos de trabalho](fluxos.md): a sequência entre departamentos.
6. [Departamentos](departamentos.md): catálogo completo de skills, comandos e agentes.
7. [Governança e limites](governanca.md): aprovações, dados e o que ainda não foi verificado.
