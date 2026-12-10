# Kit de chat: use o assistente no ChatGPT, Gemini, Claude, Instinct ou Muse

Sem terminal, sem instalação, sem agente de código. Você recebe as mesmas regras de avaliação de vagas, CV, carta, formulários e entrevistas da versão com agente, configuradas uma vez como assistente personalizado no app de chat que você já usa.

*English version: [README.md](README.md).*

## O que tem no kit

| Arquivo | O que é | Onde vai |
|---|---|---|
| [`instructions.pt.md`](instructions.pt.md) | Instruções permanentes (menos de 8.000 caracteres) | Campo de **Instruções** do assistente |
| [`knowledge/1-evaluating-postings.md`](knowledge/1-evaluating-postings.md) | Nota de aderência, elegibilidade, idioma, esforço por veredito, sinais de alerta | Enviar como arquivo de conhecimento |
| [`knowledge/2-cv-and-cover-letter.md`](knowledge/2-cv-and-cover-letter.md) | Regras de escrita, adaptação do CV, limite de páginas, estrutura da carta | Enviar como arquivo de conhecimento |
| [`knowledge/3-forms-and-interviews.md`](knowledge/3-forms-and-interviews.md) | Perguntas de triagem, formulários, preparação para entrevista, follow-up | Enviar como arquivo de conhecimento |
| [`templates/fact-sheet.pt.md`](templates/fact-sheet.pt.md) | Ficha de fatos vazia: a única fonte dos seus fatos | Enviar como arquivo de conhecimento |
| [`templates/application-log.pt.csv`](templates/application-log.pt.csv) | Registro de candidaturas vazio | Fica com você (planilha) |

Os arquivos de conhecimento estão em inglês; o assistente responde em português.

## Configuração

Os nomes dos menus mudam com frequência. Se um passo não bater com a tela, procure o recurso em negrito.

### ChatGPT

Use um **Projeto** (instruções + arquivos, disponível na maioria dos planos) ou um **GPT personalizado** (Explorar GPTs → Criar; criar exige plano pago).

1. Crie o projeto ou GPT, por exemplo "Coach de recolocação".
2. Cole o conteúdo de `instructions.pt.md` em **Instruções**.
3. Envie os três arquivos de `knowledge/` e o modelo da ficha de fatos.
4. Num GPT, ative **Pesquisa na web** e **Interpretador de código** (este último permite gerar DOCX).

### Gemini

Use um **Gem** (Gerenciador de Gems → Novo Gem).

1. Cole as instruções no campo **Instruções** do Gem.
2. Adicione os três arquivos de `knowledge/` e o modelo da ficha como **Conhecimento**.
3. Salve. Para ter um DOCX, exporte a resposta para o Google Docs e baixe de lá.

### Claude

Use um **Projeto** no claude.ai.

1. Cole as instruções em **Instruções do projeto**.
2. Adicione os três arquivos de `knowledge/` e o modelo da ficha ao **Conhecimento do projeto**.

### Instinct, Muse e outros assistentes

Cole as instruções no campo de **instruções permanentes ou personalizadas** do assistente e adicione os três arquivos de `knowledge/` e o modelo da ficha onde ele aceitar arquivos. Se ele não aceitar arquivos, cole na conversa o arquivo de conhecimento de que precisar (1 para avaliar uma vaga, 2 para CV e carta, 3 para formulários e entrevistas).

### Sem assistentes personalizados, ou sem recursos pagos

Abra uma conversa nova, cole as instruções como primeira mensagem e anexe os arquivos. Você vai repetir isso a cada conversa, então as opções acima compensam.

## Primeira conversa

1. Cole ou envie seu CV atual e diga "monte minha ficha de fatos".
2. Responda às perguntas. Confira cada número e data: a ficha é a única fonte que ele vai usar.
3. Salve a ficha confirmada como arquivo e **adicione ao conhecimento do assistente**, no lugar do modelo vazio. Assistentes de chat não guardam arquivos entre conversas, então sempre que você corrigir um fato ele entrega a ficha atualizada e você troca o arquivo.

## Uso no dia a dia

- **Triagem:** cole a vaga (o texto, não só o link) e peça "avalie esta vaga". Você recebe aplicar / aplicar com ressalvas / não aplicar, com os motivos.
- **CV e carta:** "adapte meu CV e escreva uma carta para esta vaga". Ele parte da ficha e entrega Markdown para colar num modelo de uma coluna no Word ou Docs, ou um DOCX quando o app consegue criar arquivos.
- **Formulários:** cole as perguntas e os limites de caracteres.
- **Entrevista:** "me prepare para a entrevista com [nome, cargo] para esta vaga", depois peça uma entrevista simulada.
- **Registro:** cole as linhas do seu registro no início; após cada evento ele entrega a linha para você colar de volta.

Ele nunca se candidata nem envia nada por você. Cada candidatura é enviada por você.

## O que a versão de chat não faz

A versão com agente (veja o [README](../README.md) principal) faz o que um app de chat não consegue: busca diária em portais de vagas, deduplicação entre buscas, ranqueamento de lotes de vagas, CVs em LaTeX compilados e conferidos página a página, sincronização de status pelo Gmail e painel de acompanhamento. Use o kit de chat para uma vaga por vez.
