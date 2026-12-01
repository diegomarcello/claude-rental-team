# Documentos da empresa

A empresa pode enviar práticas jurídicas, pareceres, modelos, políticas e procedimentos próprios. Eles são indexados em um banco vetorial que ela mesma conecta, e as skills passam a consultá-los.

> **Componente opcional e externo.** O banco vetorial e o modelo de vetorização são escolhidos, instalados e contratados pela empresa. Sem eles, o restante do pacote funciona normalmente.

## Como funciona

1. **Leitura.** O arquivo é lido no computador e dividido em trechos.
2. **Revisão.** Uma verificação procura dados pessoais antes de qualquer envio.
3. **Vetorização.** Um modelo transforma cada trecho em uma representação numérica.
4. **Indexação.** O banco vetorial guarda essa representação.
5. **Consulta.** Em um pedido, o Claude busca os trechos próximos e cita a origem.

## Componentes aceitos

| Banco vetorial | Onde ficam os vetores | O que é preciso |
|---|---|---|
| ChromaDB local | Na pasta do projeto | Pacote Python `chromadb` |
| ChromaDB em servidor | No servidor da empresa | Endereço e, se houver, token |
| Pinecone | Na nuvem do Pinecone | Conta, índice de documentos e chave |

| Vetorização | Para onde vai o texto | Observação |
|---|---|---|
| Ollama, modelo `bge-m3` | Permanece no computador | Multilíngue, indicado para português |
| Padrão do ChromaDB | Permanece no computador | Modelo voltado principalmente ao inglês |
| Serviço compatível com a API da OpenAI | Para o provedor escolhido | Inclui OpenAI e Voyage AI; exige chave |

A combinação de ChromaDB local com Ollama não envia dados para fora do computador depois de instalados os programas e o modelo.

## Instalar e conectar

Adicione o plugin `rt-knowledge` pela [tela de plugins](primeiros-passos.md#1-instalar-no-claude-ai-ou-no-aplicativo). A configuração executa programas e lê chaves em variáveis de ambiente: foi escrita para o Claude Code e não foi testada no aplicativo.

```
/rt-knowledge:knowledge-setup
```

A mesma etapa é oferecida na [configuração da empresa](primeiros-passos.md). O Claude pergunta a combinação desejada, orienta a instalação e testa a conexão. As chaves de acesso são definidas como variáveis de ambiente no terminal. **Nunca as digite na conversa.**

## Enviar documentos

```
/rt-knowledge:knowledge-ingest
```

Formatos aceitos: `.txt`, `.md`, `.docx` e `.pdf` com texto selecionável, com até 20 MB. Documentos digitalizados precisam de reconhecimento de texto antes.

| Pergunta | Opções |
|---|---|
| Tipo | Prática jurídica, modelo de contrato, política, procedimento, orientação de caso, manual da marca, conteúdo de marketing, campanha ou outro |
| País | Brasil, Estados Unidos, Europa ou todos |
| Situação | Rascunho ou aprovado, com a indicação de quem aprovou |

Antes do envio, o Claude mostra uma prévia com a quantidade de trechos, os possíveis dados pessoais e os destinos externos. Enviar o mesmo arquivo novamente atualiza o conteúdo. Também é possível listar, remover e reindexar.

## Consultar

Basta fazer o pedido normalmente, ou perguntar de forma direta:

| Pedido | Resultado esperado |
|---|---|
| "O que a nossa prática jurídica diz sobre caução?" | Trechos citados com título, seção e situação |
| "Revise este contrato conforme os nossos modelos aprovados" | Revisão que indica onde o texto se afasta do modelo |

## Qual fonte prevalece

1. A lei e as normas oficiais indicadas na referência do país.
2. As decisões confirmadas no `company-context.md`.
3. Documentos da empresa aprovados.
4. Documentos em rascunho, apenas como informação.

Quando um documento contraria a lei ou uma decisão confirmada, o Claude deve mostrar os dois e indicar quem resolve.

## Onde ficam os dados

| Dado | Local |
|---|---|
| Texto dos trechos, lista de documentos e configuração | `private/knowledge/` no projeto da empresa |
| Vetores, identificadores, país e tipo | Banco vetorial escolhido |
| Texto e perguntas de busca, se o serviço de vetorização for externo | Provedor contratado |
| Registro da autorização de envio externo | Pasta pessoal do usuário no computador |

## Cuidados e limites

- Envie cópias anonimizadas. Processos com nomes e documentos sob sigilo exigem decisão de quem responde pela proteção de dados.
- A verificação de dados pessoais procura padrões, como CPF e e-mail. Ela não reconhece nomes nem endereços.
- Os vetores podem permitir a reconstrução parcial do texto. Trate o banco vetorial como local de dados sensíveis.
- A autorização de envio externo e a liberação de dados pessoais são registradas quando o Claude executa o comando após a sua resposta. O programa não confirma a identidade de quem autorizou: confira os comandos antes de permiti-los.
- Não há controle de acesso por usuário: quem abre o projeto consulta todos os documentos.
- Para compartilhar a base na equipe, é preciso compartilhar a pasta `private/knowledge/` por um meio controlado pela empresa.
- Cabeçalhos, rodapés e notas de rodapé de arquivos `.docx` não são lidos.
- A conexão com o Pinecone e com serviços externos de vetorização foi testada apenas em simulação. Faça um teste com dados fictícios antes do uso.
