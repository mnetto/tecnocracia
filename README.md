# Tecnocracia

Código e conteúdo do [tecnocracia.com.br](https://tecnocracia.com.br), gerado com [Hugo](https://gohugo.io) e editado com [Sveltia CMS](https://github.com/sveltia/sveltia-cms).

## Estrutura

| Caminho | O que é |
|---|---|
| `content/posts/` | Posts. Os migrados do WordPress estão em `.html`, com o HTML original preservado; os novos são `.md`. |
| `content/pages/` | Páginas (sobre, contato…). |
| `content/categories/`, `content/tags/` | Título e slug de categorias, mais as tags cujo endereço precisa ser fixado. |
| `data/comments/<wpId>.json` | Comentários arquivados do WordPress (2006 a 2016), sem e-mail nem IP. |
| `static/wp-content/uploads/` | Mídia antiga, no mesmo caminho do WordPress. |
| `static/.htaccess` | Redirects e cache. **Gerado** a partir de `tools/htaccess.base`. |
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

`layouts/` ainda é provisório; o tema (cópia visual do savona-lite) entra na Fase 2.

## Licença

Os textos seguem a licença Creative Commons descrita em [Alguns direitos reservados](https://tecnocracia.com.br/alguns-direitos-reservados/). O tema, quando chegar, mantém a licença GPL do savona-lite.
