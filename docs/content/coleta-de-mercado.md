# Coleta de mercado

A empresa pode reunir, em um banco de dados, os imóveis publicados em sites de leiloeiros e de imobiliárias, e acompanhar o que entra, muda de valor ou sai.

> **Antes de coletar, uma pessoa lê os termos do site.** Cada fonte precisa de aprovação. O programa respeita o arquivo `robots.txt`, faz pausas entre os acessos e para quando o site recusa. Ele não faz login nem contorna verificações. Se houver API ou arquivo oficial do site, prefira esse caminho.

## Configurar

```
/rt-property-management:market-data-setup
```

A mesma etapa é oferecida na [configuração da empresa](primeiros-passos.md).

| Passo | O que acontece |
|---|---|
| Armazenamento | Escolha entre banco local, cópia para MongoDB ou cópia para Supabase |
| Fonte | Informe o site, o tipo, o país, as páginas de listagem e o endereço dos termos |
| Regras | O Claude abre uma página, com a sua concordância, e define de onde vem cada informação |
| Teste | Uma página é lida e o resultado é conferido |
| Aprovação | A pessoa responsável confirma que os termos permitem a coleta |

## Onde ficam os dados

| Opção | O que é preciso |
|---|---|
| Banco local | Nada além do `python3` |
| MongoDB | Pacote `pymongo` e o endereço de conexão em variável de ambiente |
| Supabase | Chave secreta em variável de ambiente e a tabela criada com o comando fornecido |

O banco local sempre existe. O externo recebe uma cópia, depois de autorizado. **Chaves e endereços de conexão nunca são digitados na conversa.**

## O que é guardado

| Grupo | Informações |
|---|---|
| Imóvel | Título, referência, tipo, endereço, bairro, cidade, estado, área, quartos, vagas e ocupação |
| Valores | Preço, avaliação, primeiro e segundo lances, com a moeda (na Europa, definida na regra da fonte) |
| Leilão | Datas, modalidade, leiloeiro e endereço do edital |
| Acompanhamento | Endereço da página, primeira e última coleta, situação e histórico de mudanças |

Descrições livres não são guardadas, porque textos de leilão costumam citar pessoas. CPF, CNPJ, e-mail e telefone são removidos. Nomes escritos em campos curtos não são reconhecidos.

## Coletar e consultar

```
/rt-property-management:rt-market-collect all
```

| Pedido | Resultado esperado |
|---|---|
| "Rode a coleta e diga o que mudou desde ontem" | Imóveis novos, alterados e removidos |
| "Liste leilões em Campinas até R$ 400 mil com praça em dezembro" | Lista filtrada |
| "Exporte os resultados para planilha" | Arquivo CSV no projeto |

Quando as regras não encontram título ou valor, a página fica pendente, e o Claude pode completar a partir do texto. Se o site recusar o acesso, a fonte é interrompida. Imóveis só são marcados como removidos depois de uma coleta completa.

## Transformar em processo automático

```
/rt-property-management:market-data-schedule
```

Como os dados e as autorizações ficam no computador, a tarefa precisa rodar localmente.

| Onde agendar | Condição |
|---|---|
| Tarefa agendada no Claude Cowork | Computador ligado e aplicativo aberto; conferir se há acesso aos sites |
| Tarefa agendada no Claude Code para computador | Computador ligado e aplicativo aberto |
| Comando `/loop` em uma sessão | Somente com a sessão aberta; expira em 30 dias |
| Agendador do sistema, sem o Claude | Não usa o modelo; páginas pendentes aguardam |
| Rotinas na nuvem | Não atendidas, pois não acessam os arquivos locais |

A instrução da tarefa deve proibir novas aprovações e novas tentativas em fontes bloqueadas.

## Cuidados

- Os valores são de oferta, não verificados, e podem estar desatualizados.
- Antes de qualquer lance, leia o edital oficial e a matrícula.
- Para triar oportunidades, use o departamento de aquisições; para comparativos de avaliação, informe que são preços pedidos.
- Defina por quanto tempo os dados serão mantidos.

## Limites

- Páginas que dependem de JavaScript não são lidas pelo programa. Nesses casos, o Claude pode coletar pelo navegador, somente em fonte aprovada, e importar o resultado.
- Quando o site muda, as regras precisam ser ajustadas.
- A coleta e o banco local foram testados em sites simulados e em um site público de treino; o MongoDB, em um servidor temporário. **Sites reais de leilões e imobiliárias, o Supabase e o agendamento no Claude não foram testados.**
