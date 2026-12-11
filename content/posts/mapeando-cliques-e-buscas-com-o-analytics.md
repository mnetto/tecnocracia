---
title: "Mapeando cliques e buscas com o Analytics"
slug: "mapeando-cliques-e-buscas-com-o-analytics"
date: 2007-03-15T14:43:29-03:00
lastmod: 2007-04-30T12:40:33-03:00
description: "Quase todo mundo que tem um blog ou site e está antenado nos produtos Google usa o Analytics . O analisador de tráfego da empresa de Internet mais…"
categories: ["internet"]
tags: []
wpId: 57
comments: false
---

Quase todo mundo que tem um blog ou site e está antenado nos produtos Google usa o [Analytics](http://www.google.com/analytics "Google Analytics"). O analisador de tráfego da empresa de Internet mais conhecida da atualidade tem muitas facetas pouco exploradas por seus usuários, ou por falta de experiência, curiosidade ou tempo mesmo. Uma delas, muito interessante na minha opinião, é o comando javascript urchinTracker().

Muita gente não sabe, mas o urchinTracker pode ser usado em qualquer parte do seu site, para mapear páginas, eventos e cliques. Isso mesmo, você pode mapear até os cliques que saem do seu site (banners e trackbacks, por exemplo) com o Analytics. Como? Assim:

<ol class="code">
<li>&lt;a href=&#8221;http://site.com&#8221; onClick=&#8221;urchinTracker(&#8216;/externo/site.com&#8217;);&#8221;&gt;Site.com&lt;/a&gt;</li>
</ol>

O evento onClick capturará o “clique” do seu usuário sobre o link indicado e contará como um “acesso” ao site.com na “pasta” externo. Você acessa os dados relatados na seção Content Performancing -> Top Content (ou Content Drill Down). O termo “externo” aparecerá como um folder, um diretório, e clicando nele você terá a relação detalhada de todos os sites que foram clicados.

Como você pode mapear qualquer coisa, pense em mapear por exemplo, onde (em que parte do seu layout) o usuário clica mais. Para acessar uma determinada categoria, ele clica mais na lista principal de categorias do site, ou na lista de categorias a qual um post pertence? Basta você criar termos específicos que serão utilizados em cada caso.

**Mapeando buscas**

Ok, você sabe os termos mais pesquisados pelos seus usuários que chegam ao seu site através de um mecanismo de busca como o Google ou o Yahoo. Mas se alguém lhe perguntar quais os termos mais pesquisados em seu site, você sabe informar? Tem como cruzar esses dados com “de onde ele veio” ou “qual o sistema operacional utilizado” ?

Se você usa o WordPress como CMS, basta inserir essas linhas logo após ter chamado o script do Google:

<ol class="code">
<li>&lt;? if ($_GET[&#8216;s&#8217;]&amp;&amp;!$_GET[&#8216;paged&#8217;]) { ?&gt;</li>
<li>&lt;script language=&#8221;javascript&#8221;&gt;</li>
<li>urchinTracker(&#8216;/busca/&lt;?=urlencode($_GET[&#8216;s&#8217;]);?&gt;&#8217;);</li>
<li>&lt;/script&gt;</li>
<li>&lt;? } ?&gt;</li>
</ol>

Dessa forma, em toda busca realizada dentro do seu site ( $\_GET\[s\] ) e sem repetir a análise nas páginas anteriores ( !$\_GET\[paged\] ), o urchinTracker será chamado capturando o termo pesquisado (com urlencode para evitar problemas com espaços e outros caracteres) para o Analytics.

Você tem alguma dica do Analytics? Compartilha com a gente!
