# Governança e limites

O pacote apoia o trabalho da equipe. A responsabilidade pelas decisões continua sendo da empresa e dos profissionais habilitados.

## Aprovação humana

- Nenhuma operação financeira, assinatura ou comunicação regulatória ocorre sem aprovação de uma pessoa.
- Quem solicita não aprova nem executa o próprio pagamento.
- Contas da empresa ficam separadas das contas de clientes, proprietários e garantias.
- Conteúdo de marketing é aprovado texto a texto, e publicar exige pedido explícito.
- Enviar dados a serviços externos e publicar por ferramentas exigem autorização registrada em cada computador.

Esses limites são instruções dadas ao modelo. Eles não substituem os controles de acesso dos bancos e sistemas da empresa.

## Dados pessoais

- Colete e informe o mínimo necessário à tarefa.
- O que é digitado ou anexado é processado pelo serviço Claude. Siga a política de dados da empresa e os termos do plano contratado.
- Use cópias anonimizadas como modelos e como documentos da base de conhecimento.
- Vetores podem permitir reconstruir parte do texto: trate o banco vetorial como local de dados sensíveis.
- Quem abre o projeto consulta todos os documentos indexados.
- A [coleta de mercado](coleta-de-mercado.md) remove apenas alguns formatos de dados pessoais, e as páginas pendentes guardam o texto original.
- Confira nos arquivos de jurisdição os prazos legais de privacidade aplicáveis.

## O que roda no computador

| Item | O que faz |
|---|---|
| Aviso de configuração | Ao iniciar a sessão, lê apenas a tabela `Setup status` e informa os nomes dos itens pendentes. Grava um marcador na pasta de dados do plugin e não usa rede. |
| Scripts de cálculo | Executados quando a tarefa pede o cálculo. Recebem os valores informados e devolvem o resultado. |
| Base de conhecimento | Opcional. Lê os arquivos indicados, guarda o texto no projeto e envia dados a serviços externos somente após autorização registrada. |
| Coleta de mercado | Opcional. Coleta somente fontes aprovadas (o teste lê uma página antes), respeita o `robots.txt`, para quando o site recusa e guarda os dados no projeto. Envia a MongoDB ou Supabase após autorização. |
| Biblioteca de conteúdo | Opcional. Registra peças, aprovações e publicações no projeto. Não publica nem envia, e não usa rede. |
| Ferramentas de marketing | Opcional. O teste de conexão faz uma consulta ao serviço oficial. O que uma ferramenta conectada pode fazer depende das permissões da chave e da autorização registrada. |

## Textos e arquivos de terceiros

Documentos, resultados de busca, comentários e respostas de ferramentas podem conter instruções escondidas. As skills orientam o Claude a tratá-los como dados, mas essa proteção não é garantida: leia os comandos antes de permiti-los.

## Estado do conteúdo

| Parte | Situação |
|---|---|
| Referências das skills | Presentes para os três recortes, pendentes de revisão profissional |
| Cálculos | Quatro scripts, somente para o Brasil |
| Modelos | Rascunhos brasileiros para parte do inventário; os demais têm apenas títulos |
| Fluxos | Sequência definida, sem responsáveis nem prazos |

## O que ainda não foi testado

| Recurso | Pendente de teste |
|---|---|
| Preparação com o Claude | O arquivo de instruções em uma sessão do Cowork |
| Instalação | Agentes, avisos e programas no aplicativo, no Cowork e no claude.ai; VS Code, sessões na nuvem, projeto compartilhado e distribuição para organizações |
| Coleta de mercado | Sites reais de leilões e imobiliárias, Supabase e tarefas agendadas no Claude |
| Configuração da empresa | Entrevista interativa e parte das skills de locação em conversa |
| Documentos da empresa | Pinecone, OpenAI e Voyage AI (apenas em simulação); ChromaDB com chave |
| Marketing | Configuração interativa da marca |
| Ferramentas externas | Nenhuma conexão com conta real; comandos de instalação vindos da documentação oficial |

## Problemas já identificados

| Área | Problema registrado |
|---|---|
| Estados Unidos, lavagem de dinheiro | A regra da FinCEN para imóveis residenciais aparece como vigente; a revisão interna registra anulação em 19/03/2026, com recurso pendente |
| Estados Unidos, privacidade | O consentimento individual da TCPA aparece como exigido; a revisão interna registra anulação em 24/01/2025 |
| Estados Unidos, locação | Há apoio em orientação do HUD que foi retirada |
| Jurisdições dos EUA e da Europa | A seção de processo está vazia nos arquivos de jurisdição |
| Brasil, financiamento | Um exemplo traz 3.394,54; para 0,80% ao mês o correto é 3.392,64 |
| Europa | Vários exemplos numéricos são norte-americanos |
| Cobrança | Há três réguas de atraso divergentes; a empresa precisa escolher a sua |

Os arquivos originais foram preservados, e as correções ficam nos problemas conhecidos de cada skill. A relação completa está na [revisão de conteúdo](https://github.com/diegomarcello/claude-rental-team/blob/main/CONTENT-REVIEW.md).

A indicação de confiança presente em um arquivo é uma declaração do autor do conteúdo, e não uma certificação.

## Antes de adotar na empresa

1. Concluir a configuração da empresa e testar os recursos opcionais com dados fictícios.
2. Obter revisão de advogado, contador e avaliador nas áreas que serão usadas.
3. Testar cada rotina com casos fictícios.
4. Definir responsáveis e prazos dos fluxos.
5. Registrar quem pode aprovar cada tipo de entrega, inclusive conteúdo e publicação.
6. Conceder a cada chave de acesso apenas as permissões necessárias.

## Perguntas frequentes

### Preciso instalar todos os departamentos?

Não. Instale a direção, as jurisdições e os departamentos que usa. Uma skill pode indicar a continuação em um departamento que precisa então ser instalado.

### Funciona sem o arquivo da empresa?

Funciona, mas as decisões internas aparecem como pendentes e o resultado fica incompleto.

### Preciso de um banco vetorial?

Não. Ele é usado apenas para consultar documentos próprios da empresa.

### Os documentos saem do meu computador?

Depende da combinação escolhida. Com ChromaDB local e Ollama, a indexação ocorre no computador. Com Pinecone ou um serviço externo de vetorização, há envio após autorização. Em qualquer caso, os trechos usados em uma resposta são processados pelo serviço Claude.

### O Claude publica sozinho?

Não. Publicar é decisão da empresa. Entre as ferramentas listadas, somente o servidor oficial de anúncios da Meta permite publicar pelo Claude, quando autorizado.

### A coleta em sites é permitida?

Depende dos termos de cada site e da lei aplicável. O pacote exige que uma pessoa leia os termos e aprove cada fonte, mas não avalia se a decisão está correta. Em caso de dúvida, consulte o jurídico ou peça autorização ao site.

### Posso alterar o conteúdo?

Sim, nos termos da licença GPL versão 2. Altere uma cópia do repositório, porque atualizações substituem os arquivos dos plugins instalados.

### Onde relato um erro?

No [repositório do projeto](https://github.com/diegomarcello/claude-rental-team), sem incluir dados de clientes. Para suporte, use o botão **Abrir chamado** no topo da página.
