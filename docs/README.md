# Documentação e site

Apresentação do pacote em português, publicada como site estático.

| Caminho | Conteúdo |
|---|---|
| `content/*.md` | Texto das páginas em português. Edite aqui. |
| `content/en/*.md` | Texto das páginas em inglês (`en/*.html`). Cada página tem a mesma posição em `PAGES` e `PAGES_EN`. |
| `build.py` | Gera os arquivos `.html` a partir do texto e do repositório. |
| `assets/` | Estilo, ícone, o botão de copiar e o arquivo de preparação (`preparacao-claude.txt`), que a pessoa anexa no Cowork. |
| `*.html` | Gerados. Não edite à mão. |

## Gerar

É preciso o Python 3.12 ou mais recente.

```bash
python3 docs/build.py
python3 -m unittest discover -s tests
```

Para criar uma página, adicione o arquivo em `content/` e em `content/en/`, e inclua os dois em `PAGES` e `PAGES_EN`, no `build.py`. O botão de chamado de suporte (`SUPPORT_URL`) e a troca de idioma ficam no cabeçalho de todas as páginas. Um departamento novo também precisa de uma entrada em `DEPARTMENTS`.

Gere novamente depois de editar o texto ou de mudar plugins, skills, comandos, agentes ou fluxos. O catálogo e os fluxos são lidos do repositório. O teste falha se os arquivos `.html` estiverem desatualizados.

## Ver localmente

Abra `docs/index.html` no navegador.

## Publicar no GitHub Pages

1. Envie a pasta para a branch `main`.
2. No repositório, abra **Settings → Pages**.
3. Em **Source**, escolha **Deploy from a branch**, branch `main`, pasta `/docs`.

O site fica público. Não coloque nesta pasta dados da empresa, de clientes ou de pessoas.
