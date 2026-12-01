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
| Teste | Uma página é lida, antes da aprovação, e o resultado é conferido. Nenhum anúncio é gravado |
| Aprovação | A pessoa responsável confirma que os termos permitem a coleta |

É preciso aprovar de novo quando mudam o endereço, as regras ou os termos de uma fonte. As aprovações valem para o caminho da pasta do projeto: se ela for movida ou renomeada, aprove outra vez as fontes e o banco externo.

## Como o site é acessado

| Aspecto | Comportamento |
|---|---|
| Identificação | O programa se apresenta como `claude-rental-team-collector`, com a versão e, se a empresa informar, um contato |
| Pausa | 5 segundos entre acessos por padrão, nunca menos de 2. Um `Crawl-delay` em número inteiro no `robots.txt` pode aumentar a pausa |
| Alcance | Somente o endereço do site da fonte, com ou sem `www.`. Outro subdomínio precisa de outra fonte |
| Páginas | HTML ou XML de até 3 MB, com no máximo 5 redirecionamentos. Arquivos PDF não são lidos |
| Interrupção | A fonte para se o site responder 401, 403, 407, 429, 451 ou 503, pedir verificação humana ou não entregar o `robots.txt` (a ausência do arquivo não interrompe) |

> **Versão do Python para coletar.** É preciso o Python 3.14.5 ou mais recente, ou a partir da 3.13.14 na série 3.13 (confira com `python3 --version`). Versões anteriores ignoram parte das regras do `robots.txt`: nelas, o teste, a aprovação e a coleta param com um aviso. Consultar, importar e enviar os dados funciona a partir do Python 3.12.

## Onde ficam os dados

| Opção | O que é preciso |
|---|---|
| Banco local | Nada além do `python3` 3.12 ou mais recente |
| MongoDB | Pacote `pymongo` e o endereço de conexão em variável de ambiente |
| Supabase | Chave secreta em variável de ambiente e a tabela criada com o comando fornecido |

O banco local sempre existe. O externo recebe uma cópia, depois de autorizado. **Chaves e endereços de conexão nunca são digitados na conversa.**

Os nomes do banco, da coleção, da tabela e das variáveis de ambiente podem ser alterados na configuração.

## O que é guardado

| Grupo | Informações |
|---|---|
| Imóvel | Título, referência, tipo, endereço, bairro, cidade, estado, área, quartos, vagas e ocupação |
| Valores | Preço, avaliação, primeiro e segundo lances, com a moeda (na Europa, definida na regra da fonte) |
| Leilão | Datas, modalidade, leiloeiro e endereço do edital |
| Acompanhamento | Endereço da página, primeira e última coleta, situação e histórico de mudanças |

Descrições livres não são guardadas no banco, porque textos de leilão costumam citar pessoas. A remoção de dados pessoais reconhece apenas alguns formatos:

| Removido | Não reconhecido |
|---|---|
| CPF, com pontuação ou com 11 dígitos seguidos | Nomes |
| CNPJ com pontuação | CNPJ sem pontuação |
| Telefone brasileiro com DDD entre parênteses | Telefones em outros formatos, inclusive dos Estados Unidos e da Europa |
| Número de seguro social dos EUA com hífens | Documentos de identificação europeus |
| E-mail | Endereços de pessoas escritos em campos do imóvel |

> **Páginas pendentes guardam texto.** Quando as regras não encontram título ou valor, até 20 mil caracteres do texto da página ficam em `private/market-data/pending/` e podem citar pessoas. O arquivo é apagado quando o anúncio é completado.

## Coletar e consultar

```
/rt-property-management:rt-market-collect all
```

| Pedido | Resultado esperado |
|---|---|
| "Rode a coleta e diga o que mudou desde ontem" | Imóveis novos, alterados e removidos |
| "Liste leilões em Campinas até R$ 400 mil com praça em dezembro" | Lista filtrada |
| "Exporte os resultados para planilha" | Arquivo CSV no projeto |

| É possível filtrar por | Observação |
|---|---|
| Fonte, cidade, estado, transação e tipo de imóvel | Basta parte do texto; acentos precisam coincidir |
| Situação | Por padrão aparecem só os anúncios ativos; é possível pedir os removidos ou todos |
| Valor máximo | Compara o preço ou, na falta dele, o primeiro lance e depois o segundo |
| Área mínima | Anúncios sem área ficam de fora |
| Data da primeira coleta e período das praças | Datas de leilão consideram a primeira e a segunda praça |

A lista mostra até 50 anúncios, salvo pedido de outro número; a exportação em CSV traz todos os encontrados.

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
- Defina por quanto tempo os dados serão mantidos. A limpeza (`purge`) apaga, somente no banco local, os anúncios retirados dos sites há mais dias do que o informado. Cópias externas e páginas pendentes precisam ser apagadas à parte.

## Limites

- Páginas que dependem de JavaScript não são lidas pelo programa. Nesses casos, o Claude pode coletar pelo navegador, somente em fonte aprovada, e importar o resultado.
- Quando o site muda, as regras precisam ser ajustadas.
- Por padrão, uma execução lê até 50 páginas de listagem e 50 anúncios por fonte; cada fonte pode ser ajustada até 500. Quando o limite interrompe a leitura, os imóveis removidos não são avaliados.
- A coleta e o banco local foram testados em sites simulados e em um site público de treino; o MongoDB, em um servidor temporário. **Sites reais de leilões e imobiliárias, o Supabase e o agendamento no Claude não foram testados.**
