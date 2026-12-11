# Tecnocracia

Código e conteúdo do [tecnocracia.com.br](https://tecnocracia.com.br), gerado com [Hugo](https://gohugo.io) e editado com [Sveltia CMS](https://github.com/sveltia/sveltia-cms).

## Estrutura

| Caminho | O que é |
|---|---|
| `content/posts/` | Posts, todos em Markdown (`.md`). Os migrados do WordPress foram convertidos por `tools/html2md.py` e mantêm em HTML embutido o que o Markdown não expressa (figuras com legenda, imagens alinhadas, vídeos, tabelas). |
| `content/pages/` | Páginas (sobre, contato…). |
| `content/categories/`, `content/tags/` | Título e slug de categorias, mais as tags cujo endereço precisa ser fixado. |
| `data/comments/<wpId>.json` | Comentários arquivados do WordPress (2006 a 2016), sem e-mail nem IP. |
| `static/wp-content/uploads/` | Mídia antiga, no mesmo caminho do WordPress. |
| `static/.htaccess` | Redirects e cache. **Gerado** a partir de `tools/htaccess.base`. |
| `themes/tecnocracia/` | Tema: visual do antigo Savona Lite, HTML reescrito para SEO (JSON-LD, Open Graph, canonical, breadcrumb), sem jQuery nem fontes externas. |
| `static/admin/` | Painel do [Sveltia CMS](https://sveltiacms.app) em `/admin/`. |
| `tools/` | Migração e validação (ver abaixo). |

## Migração do WordPress (Fase 1)

```bash
# 1. Exportar do WordPress (só leitura no servidor)
# (no servidor do WordPress, a partir da pasta da instalação; se o PHP padrão da linha de
#  comando for antigo, aponte WP_CLI_PHP para um PHP 8.3)
ssh <servidor> 'cd <pasta-do-wordpress> && wp --skip-plugins --skip-themes eval-file -' < tools/wp-export.php > export.raw
# (extrair o JSON entre @@JSON-BEGIN@@ e @@JSON-END@@ para export.json)

# 2. Converter para Hugo (posts, páginas, termos, comentários, menus e .htaccess)
python3 -I tools/wp2hugo.py export.json .

# 3. Validar URLs num Apache (local ou homologação)
python3 -I tools/make-url-list.py export.json tools/generated/url-checks.tsv [logs.txt Páginas.csv]
python3 -I tools/check-urls.py http://127.0.0.1:8099 tools/generated/url-checks.tsv falhas.tsv
python3 -I tools/internal-links.py public links.tsv && python3 -I tools/check-urls.py http://127.0.0.1:8099 links.tsv
```

A mídia veio de `wp-content/uploads/` do WordPress, sem as pastas `wpdiscuz`, `elementor`, `wpallimport*` e `wpcf7_uploads`. **Também ficou fora** `2007/12/wordpress2007-12-11xml`, um export antigo do WordPress com dados pessoais de comentaristas, bloqueado no `.gitignore`.

## Build local

```bash
hugo --gc --minify            # gera public/
npx pagefind@1.6.0 --site public   # índice da busca (/busca/)
hugo server                   # pré-visualização (sem Analytics/AdSense)
```

## Deploy

`.github/workflows/deploy.yml` gera o site (Hugo + Pagefind) e publica por rsync, enviando só os arquivos alterados:

- **push na `main`** que mexa no site (mudanças só em `README.md` ou `tools/` não disparam);
- **de hora em hora**, mas só quando um post agendado entrou no ar desde a última publicação (compara a lista de conteúdos publicados com a guardada no cache do Actions; sem novidade, o job termina sem tocar no servidor);
- **manualmente** em *Actions → Deploy → Run workflow*.

- **Homologação** (`hml.tecnocracia.com.br`): sempre. Sai com `noindex`, `robots.txt` bloqueando tudo e sem Analytics/AdSense.
- **Produção**: só quando a variável de repositório `DEPLOY_PRODUCAO` for `true` (na virada).

Os dados do servidor ficam nos *secrets* do repositório. Cada destino tem sua própria chave SSH, presa no servidor a uma única pasta, só para escrita (`rrsync -wo`).

## Painel (Sveltia CMS)

Em `/admin/`, entre com **Sign In with Token**: um token *fine-grained* do GitHub, só para este repositório, com permissão *Contents: Read and write*. Posts novos são `.md`; os migrados (`.html`) aparecem em “Posts antigos” para correções. A versão do Sveltia está fixada com hash de integridade em `static/admin/index.html`; para atualizar, troque a versão e recalcule o hash (`openssl dgst -sha384 -binary sveltia-cms.js | openssl base64 -A`).

## Comentários

Os antigos ficam em `data/comments/` e são exibidos estaticamente. Posts novos (`comments: true` e data a partir de `params.commentsSince` no `hugo.toml`) usam o [Giscus](https://giscus.app), com as Discussions do repositório; preencha `params.giscus.repoId`/`categoryId` depois de instalar o app.

## Licença

Os textos seguem a licença Creative Commons descrita em [Alguns direitos reservados](https://tecnocracia.com.br/alguns-direitos-reservados/). O tema, quando chegar, mantém a licença GPL do savona-lite.
