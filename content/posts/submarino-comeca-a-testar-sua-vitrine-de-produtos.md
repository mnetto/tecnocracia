---
title: "Submarino começa a testar sua vitrine de produtos"
slug: "submarino-comeca-a-testar-sua-vitrine-de-produtos"
date: 2009-08-23T13:11:55-03:00
lastmod: 2009-08-23T13:11:55-03:00
description: "Submarino começa a testar sua vitrine de produtos em formato widget, ainda sem anúncio aos afiliados. O Tecnocracia teve acesso ao mecanismo e divulga aqui como configurá-lo em seu site."
categories: ["internet", "negocios"]
tags: ["Beta", "Exclusivo", "Lançamento", "submarino", "Vitrine", "Widget"]
wpId: 677
comments: false
---

<p><img loading="lazy" decoding="async" class="alignright size-full wp-image-678" title="vitrine-submarino" src="/wp-content/uploads/2009/08/vitrine-submarino.jpg" alt="vitrine-submarino" width="189" height="367" srcset="/wp-content/uploads/2009/08/vitrine-submarino.jpg 189w, /wp-content/uploads/2009/08/vitrine-submarino-154x300.jpg 154w" sizes="auto, (max-width: 189px) 100vw, 189px" />Mais de 1 ano após o lançamento da primeira versão de <a title="Vitrine Submarino 1.0 by Bernabauer" href="http://www.bernabauer.com/vitrine-submarino-10/" target="_blank">vitrine do Submarino feita pelo Bernabauer</a> (que já está na <a title="Vitrine Submarino 3.2 by Bernabauer" href="http://www.bernabauer.com/vitrine-submarino-32/" target="_blank">versão 3.2</a>), o <strong>Submarino</strong> começa a testar sua própria vitrine (em forma de <strong>widget javascript</strong>). Acabei de descobrir hoje, fuçando os links disponíveis na página de afiliados semi-escondidos (deixaram um &#8220;.&#8221; denunciador).</p>

A versão disponível (que ainda não foi anunciada aos afiliados) exibe de 1 a 4 produtos, na posição vertical (o CSS vem embutido) e uma caixa de busca no final. Pelo código no site, a exibição é feita apenas por categorias e na versão disponível só estão liberadas 6 delas: *Informática & Acessórios, Beleza & Saúde, Câmeras Digitais, Celulares & Telefonia Fixa, Eletrônicos e Perfumaria*. Senti muita falta de *livros*, por exemplo.

Além da vitrine, que você pode [configurar através deste link](http://afiliados.submarino.com.br/affiliates/imagebank_vitrine.asp "Vitrine Submarino"), há também a opção de adicionar apenas a caixa de busca, [através desse link](http://afiliados.submarino.com.br/affiliates/imagebank_caixa_busca.asp "Caixa de Busca Submarino").

<p><img loading="lazy" decoding="async" class="alignnone size-full wp-image-679" title="vitrine-submarino-busca" src="/wp-content/uploads/2009/08/vitrine-submarino-busca.gif" alt="vitrine-submarino-busca" width="192" height="194" /></p>

Sei que nem mesmo foi lançado, mas já deixo aqui dicas para o Submarino implementar:

- Plugin WordPress com página de configuração local
- Liberação de todas as categorias de produtos para a vitrine
- Possibilidade de configurar tags para que a vitrine se torne contextual ao artigo exibido
- Personalização do CSS, para exibir em qualquer formato que quisermos

### Código da Vitrine Submarino

<p><code>&lt;script language="javascript" src="http://i.s8.com.br/images/vitrine-afiliados/modelo01/vitrine_submarino.asp?franq=SEUCÓDIGOAFILIADO&amp;categ=10&amp;qtd=4"&gt;&lt;/script&gt;&lt;div id="subaf" style="text-indent:-90000px"&gt;&lt;a href="http://www.submarino.com.br"&gt;Submarino.com.br&lt;/a&gt;&lt;/div&gt;</code></p>

### Código da Caixa de Busca Submarino

<p><code>&lt;script language="javascript" src="http://i.s8.com.br/images/vitrine-afiliados/modelo02/vitrine_submarino.asp?franq=</code><code>SEUCÓDIGOAFILIADO</code><code>"&gt;&lt;/script&gt;&lt;div id="subaf" style="text-indent:-90000px"&gt;&lt;a href="http://www.submarino.com.br"&gt;Submarino.com.br&lt;/a&gt;&lt;/div&gt;</code></p>
