# Ferramentas externas

A empresa pode conectar ao marketing as plataformas que já utiliza, como Meta e Google. Para cada uma, decide o que o Claude está autorizado a fazer.

> **A decisão é da empresa.** O padrão é somente leitura. Publicar, enviar mensagens ou ativar anúncios exige autorização registrada, texto aprovado e um pedido explícito naquele momento.

## Configurar

```
/rt-marketing:tools-setup
```

A mesma etapa é oferecida na [configuração da empresa](primeiros-passos.md). O Claude pergunta, uma ferramenta por vez, quais conectar, qual o nível de permissão e quem está decidindo.

## Ferramentas

| Ferramenta | Conexão | Níveis possíveis | Publica pelo Claude? |
|---|---|---|---|
| Meta Ads | Servidor MCP oficial ou chave | Leitura, rascunho, publicação | Sim, pelo servidor oficial, se autorizado |
| WhatsApp Business Platform, Cloud API (Meta) | Chave de API | Leitura, publicação | Não: uma pessoa envia |
| Página do Facebook e Instagram | Chave de API | Leitura, publicação | Não: uma pessoa publica |
| Perfil da Empresa no Google | Chave de API, após aprovação do Google | Leitura, publicação | Não: uma pessoa publica |
| Google Ads | Servidor MCP oficial | Leitura, rascunho | Não |
| Google Analytics 4 | Servidor MCP oficial ou chave | Leitura | Não |
| Google Search Console | Chave de API | Leitura | Não |

Para WhatsApp, Facebook, Instagram e Perfil da Empresa, não foi confirmado um servidor oficial. O nível de publicação registra a decisão da empresa, mas o envio continua manual.

Outras plataformas podem ser registradas como ferramentas personalizadas, sem teste automático de conexão.

> **Servidor MCP** é o conector pelo qual o Claude Code usa as funções de uma plataforma.

## Níveis de permissão

| Nível | O que o Claude pode fazer |
|---|---|
| Leitura | Consultar dados e relatórios |
| Rascunho | Também criar rascunhos ou materiais que não ficam no ar |
| Publicação | Também publicar, enviar ou ativar, somente conteúdo aprovado e a pedido |

**O limite efetivo são as permissões da chave de acesso.** Para leitura, conceda na plataforma apenas permissões de leitura. A configuração lista quais conceder.

## Passos da conexão

1. **Decidir.** Escolher a ferramenta, o nível e o responsável.
2. **Obter a credencial** na plataforma, com as permissões listadas.
3. **Definir a chave** como variável de ambiente no terminal. **Nunca a digite na conversa.**
4. **Instalar o servidor oficial,** quando houver. O comando é executado por uma pessoa.
5. **Exigir confirmação.** Adicionar às configurações do Claude Code a regra indicada, para que cada chamada à ferramenta peça permissão.
6. **Testar** com uma consulta somente de leitura.

## Publicar por uma ferramenta

Antes de qualquer publicação, o Claude deve:

1. Confirmar que a ferramenta está autorizada e que o texto atual está [aprovado e vigente](conteudo-e-marketing.md).
2. Mostrar o texto, o destino, o público e o custo, e pedir confirmação.
3. Usar somente as funções do servidor oficial. O pacote não tem código próprio de publicação: sem um servidor capaz de publicar, uma pessoa publica.
4. Criar anúncios pausados quando a ferramenta permitir.
5. Registrar a publicação.

Essas etapas são instruções ao modelo. As regras de confirmação do Claude Code e as permissões da chave são os controles que não dependem delas.

## Regras das plataformas

| Tema | Cuidado |
|---|---|
| Anúncios imobiliários na Meta | Declarar a categoria especial de habitação e o país; há restrições de segmentação por idade, gênero, CEP, raio e públicos semelhantes |
| Mensagens pelo WhatsApp | Exigem consentimento prévio; fora da janela de atendimento, apenas modelos aprovados |
| Perfil da Empresa no Google | O acesso à API depende de aprovação do Google |
| Google Analytics | Não adicionar a opção de escrita ao servidor oficial |

## Exemplos de pedidos

| Pedido | Condição |
|---|---|
| "Quais anúncios geraram mais contatos no mês?" | Leitura na plataforma de anúncios ou de análise |
| "Crie a campanha pausada para os imóveis aprovados" | Permissão de rascunho |
| "Publique o post aprovado no Instagram" | Permissão de publicação, conector capaz e confirmação |
| "Desconecte o Google Ads" | Remove o registro; revogue também a chave na plataforma |

## Problema de certificado no macOS

Se o teste indicar falha de certificado e o Python tiver sido instalado pelo python.org, execute o arquivo **Install Certificates.command** da pasta do Python em Aplicativos. Nunca desative a verificação.

## O que foi testado

Os endereços de teste de conexão responderam e recusaram uma chave inválida. Nenhuma ferramenta foi testada com uma conta real, e os comandos de instalação dos servidores vieram da documentação oficial. Faça o primeiro teste em uma conta sem dados de produção.
