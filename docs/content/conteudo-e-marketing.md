# Conteúdo e marketing

A empresa registra sua marca, produz peças com o apoio do Claude, aprova cada texto e acompanha o que está publicado até a retirada.

> **Publicar é decisão da empresa.** Por padrão, uma pessoa publica e o pacote registra. A empresa pode autorizar a publicação por uma [ferramenta externa](ferramentas-de-marketing.md), sempre com texto aprovado e pedido explícito.

## Configurar a marca

```
/rt-marketing:brand-setup
```

A mesma etapa é oferecida na [configuração da empresa](primeiros-passos.md).

| Registro | Conteúdo |
|---|---|
| Perfil da marca | Posicionamento, público, tom de voz, vocabulário, identidade visual, canais e aprovadores |
| Regras | Textos obrigatórios, termos vetados, limite de caracteres por canal e prazo de revisão por tipo |
| Materiais | Manual da marca, anúncios e campanhas anteriores, enviados à [base de conhecimento](base-de-conhecimento.md) |

A base de conhecimento é opcional. Sem ela, a biblioteca de conteúdo funciona normalmente.

## O ciclo de uma peça

1. **Pedido.** A equipe descreve a peça e informa os dados reais do imóvel.
2. **Redação.** O Claude escreve conforme a marca e as regras do país.
3. **Verificação.** O programa aponta erros e alertas.
4. **Aprovação.** A pessoa responsável aprova aquele texto específico.
5. **Publicação.** A equipe publica, ou usa uma ferramenta autorizada, e o local é registrado.
6. **Manutenção.** Prazos, mudanças no imóvel e revisões são acompanhados.
7. **Retirada.** A peça é removida dos canais e arquivada.

| Situação | Significado |
|---|---|
| Rascunho | Em elaboração |
| Em revisão | Aguardando decisão |
| Aprovado | Liberado para publicar |
| Publicado | Registrado em ao menos um canal |
| Precisa de atualização | O imóvel mudou |
| Arquivado | Encerrado |

## O que é verificado

| Verificação | Resultado |
|---|---|
| Campos não preenchidos | Erro |
| Linguagem excludente e termos vetados pela empresa | Erro |
| Texto obrigatório ausente e limite de caracteres | Erro |
| Brasil: número do CRECI em publicidade e autorização do proprietário em anúncios de imóvel | Erro |
| Número de documento pessoal no texto | Erro |
| Prazo ou direito de imagem vencido | Erro |
| Frase que descreve o morador ideal e promessas sem comprovação | Alerta |
| Estados Unidos: identificação da corretora e moradia igualitária. Europa: classe energética | Alerta |

Um erro impede a aprovação, a menos que quem aprova registre o motivo para aceitá-lo.

> **Limite da verificação.** Ela procura padrões em uma lista inicial. Passar não significa que o texto está juridicamente correto nem livre de discriminação. A revisão humana continua necessária.

## Manutenção

```
/rt-marketing:rt-content-review
```

A revisão mostra primeiro o que está publicado e errado, depois o que vence em breve, o que aguarda aprovação e o que precisa ser reavaliado.

Quando um imóvel é vendido, alugado, retirado ou muda de preço, todas as peças com a mesma referência são marcadas:

| Pedido | Efeito |
|---|---|
| "O imóvel AP-101 foi alugado" | Lista onde cada peça ainda está publicada, para retirada |
| "O preço do AP-205 mudou" | Marca as peças para nova versão e aprovação |

Peças sem referência de imóvel não são localizadas dessa forma. A revisão não é executada sozinha: defina um dia e um responsável.

## Pedidos do dia a dia

| Pedido | Resultado esperado |
|---|---|
| "Brasil. Escreva o anúncio do imóvel AP-101 para o portal" | Texto, verificação e pendências |
| "Prepare três publicações para a campanha de dezembro" | Rascunhos registrados para revisão |
| "O que vence nos próximos 30 dias?" | Lista por prazo |
| "Atualize o anúncio com o novo valor" | Nova versão, que precisa de nova aprovação |

## Onde ficam os arquivos

| Caminho no projeto | Conteúdo |
|---|---|
| `marketing-content/brand.md` | Perfil da marca |
| `marketing-content/rules.json` | Regras da empresa |
| `marketing-content/items/` | Todas as versões de cada peça |
| `marketing-content/approved/` | Texto aprovado e vigente |
| `marketing-content/registry.json` | Situação, aprovações, publicações e histórico |

Mensagens enviadas a muitas pessoas por pré-vendas, CRM e pós-venda seguem o mesmo ciclo.

## Cuidados

- Não use imagem, depoimento ou nome de alguém sem permissão registrada.
- O aprovador é registrado pelo nome informado; o programa não confirma identidade.
- Alterar o arquivo de uma peça aprovada cancela a aprovação.
