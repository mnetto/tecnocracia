---
title: A era WordPress chegou ao fim?
slug: o-fim-do-wordpress
date: 2026-12-11T15:29:00-03:00
categories:
  - internet
tags:
  - wordpress
  - hugo
  - cms
  - blog
  - tecnocracia
  - sveltia
image: /images/posts/o-fim-do-wordpress.webp
imageAlt: Fim da era WordPress no Tecnocracia após 20 anos, com migração para Hugo e um site mais rápido, leve e seguro
description: Após 20 anos no WordPress, o Tecnocracia migra para Hugo. Entenda os motivos, os desafios de segurança e desempenho e como funciona a nova estrutura estática.
comments: true
draft: false
resumo:
  - "Depois de 20 anos e 502 posts, o Tecnocracia deixou o WordPress e virou um site estático gerado pelo Hugo."
  - "O motivo principal foi a segurança: em 2025, a Patchstack contou 11.334 novas vulnerabilidades no ecossistema WordPress, a maioria em plugins."
  - "Os endereços antigos e os 7 mil comentários foram preservados, e os posts novos têm comentários pelo Giscus."
  - "Para a web como um todo, o WordPress continua; para um blog pessoal que publica texto, ficou difícil justificar o servidor e a manutenção."
---

Em agosto de 2006, antes mesmo de inaugurar oficialmente este espaço, eu escrevi um [Prefácio](/prefacio/) que terminava assim: _“Eu te batizo: TECNOCRACIA!”_. Era a época dos blogs, do BlogCamp, da Campus Party, dos widgets na barra lateral e das discussões intermináveis nos comentários. E era, desde o primeiro post, um blog em WordPress.

Vinte anos depois, uns números para matar a saudade:

- **502 posts** publicados, com o auge em **2007: 227 posts** em um único ano (eu escrevia quase todo dia, acredite);
- **7.013 comentários** guardados, sendo que só [o post sobre o falso prêmio do SBT](/sbt-seu-aparelho-movel-foi-premiado/) juntou **1.860** deles, quase todos de gente que quase caiu no golpe;
- **2.747 arquivos** de imagens e mídias enviados ao longo dos anos;
- e uma época em que eu mesmo escrevia plugins para WordPress, como a [Família Everywhere](/plugins-da-familia-everywhere-entram-na-versao-20/) e o [Twittaí](/twittai/), e ensinava [a usar o WordPress como CMS](/wordpress-como-cms/).

Pois bem: desde hoje, o Tecnocracia não roda mais em WordPress.

## Antes de tudo: obrigado pelos peixes

Que fique claro: este não é um post de “WordPress é ruim”. O WordPress democratizou a publicação na web. Foi com ele que milhões de pessoas, eu incluído, tiveram um blog de verdade sem precisar ser programador, e ele continua movendo uma fatia gigantesca da internet. A comunidade que o mantém faz um trabalho enorme, quase sempre voluntário, e o núcleo do projeto costuma responder rápido quando algo dá errado.

Então, como diriam os golfinhos do Guia do Mochileiro: **até mais, e obrigado pelos peixes**. Foram 20 anos de ótimos peixes.

## A luta que nunca termina

O problema é que manter um WordPress seguro virou um trabalho em tempo integral, e não só para mim.

Segundo o relatório anual da Patchstack, foram encontradas **11.334 novas vulnerabilidades** no ecossistema WordPress em 2025, **42% a mais** que no ano anterior. A grande maioria (91%) estava em plugins, não no núcleo do WordPress, e quase metade delas não tinha correção disponível quando foi divulgada ([Patchstack](https://patchstack.com/whitepaper/state-of-wordpress-security-in-2026/)).

E 2026 não deu folga:

- Em julho, uma cadeia de falhas no próprio núcleo, apelidada de **wp2shell**, foi usada para instalar _webshells_ e plugins maliciosos em sites vulneráveis ([Bitdefender](https://www.bitdefender.com/blog/businessinsights/technical-advisory-wp2shell-unauthenticated-remote-code-execution-full-site-takeover-wordpress-core), [Wiz](https://wiz.io/blog/wp2shell-cve-2026-63030-cve-2026-60137));
- Em agosto, uma falha crítica no formulário de envio de arquivos do **Elementor Pro**, plugin com mais de 6 milhões de instalações, passou a ser explorada no mesmo dia em que a correção saiu ([Wordfence](https://www.wordfence.com/blog/2026/09/attackers-actively-exploiting-critical-vulnerability-in-elementor-pro-plugin/));
- Em setembro, outra falha no núcleo começou a ser explorada horas depois do anúncio da correção ([eSecurity Planet](https://www.esecurityplanet.com/threats/news-wordpress-core-cve-2026-87902-rce-exploited/));
- E até o **PHP**, a linguagem por baixo de tudo isso, precisou de correções de emergência com o caso **PHP2Shell**. Justiça seja feita: até o fim de outubro não havia confirmação de nenhum WordPress invadido por esse caminho ([Wordfence](https://www.wordfence.com/blog/2026/10/php2shell-update-still-no-confirmed-wordpress-compromises-and-answers-to-the-questions-were-hearing-most/)), mas o susto foi grande.

Não é novidade, claro. Em 2013 eu já escrevia por aqui que o [WordPress estava sob ataque](/wordpress-sob-ataque/). A diferença é a escala e a velocidade: hoje a janela entre a divulgação de uma falha e os primeiros ataques é de horas. Para quem mantém um blog pessoal no tempo livre, isso significa viver atualizando plugin, torcendo para que a atualização não quebre nada.

## O peso no servidor

Tem também o lado da hospedagem. Cada visita a um blog em WordPress executa PHP e consulta o banco de dados, mesmo que a página seja exatamente igual à de cinco minutos atrás. Plugins de cache ajudam, mas a conta continua chegando.

E quem mais pesa nem são os leitores, e sim os robôs: os que vêm testar senhas no `wp-login.php`, os que procuram plugins vulneráveis, os que tentam baixar `backup.sql.gz` e `.env` na esperança de alguém ter esquecido um arquivo ali. Em hospedagem compartilhada, isso tudo disputa o mesmo processador. Durante esta migração, inclusive, o servidor chegou a travar e reiniciar com a carga lá no alto.

## O que mudou por aqui

O Tecnocracia agora é um **site estático**, gerado pelo [Hugo](https://gohugo.io/). Em vez de montar cada página na hora da visita, todas as páginas são geradas de uma vez, já prontas, e o servidor só precisa entregar arquivos. Sem PHP, sem banco de dados, sem painel de login exposto na internet.

Na prática:

- **Os endereços continuam os mesmos.** Testei mais de 5 mil URLs antigas, incluindo os links do tempo do `?p=123`, e todas levam ao lugar certo;
- **Os 7 mil comentários antigos estão preservados**, cada um no seu post;
- **Os posts novos têm comentários pelo** **[Giscus](https://giscus.app/)**, que guarda tudo nas Discussions do GitHub (basta uma conta no GitHub para comentar);
- **A busca continua funcionando**, agora com o [Pagefind](https://pagefind.app/), que roda direto no navegador;
- **Eu escrevo pelo navegador**, num painel ([Sveltia CMS](https://github.com/sveltia/sveltia-cms)) que grava os posts no repositório, e a publicação acontece sozinha em um ou dois minutos;
- **O código é aberto** e está no GitHub, para quem tiver curiosidade.

O resultado é um site mais leve, mais rápido e com muito menos para dar errado. O tal `wp-login.php`, por exemplo, hoje só devolve um “proibido” para os robôs que insistem.

## Quer fazer o mesmo?

Se você ficou com vontade de experimentar, recomendo o post do meu amigo **Janio Sarmento**, [Como criei este blog sem gastar um centavo (e sem tocar em WordPress)](https://devops.sarmento.org/posts/como-criei-este-blog-sem-gastar-um-centavo-e-sem-tocar-em-wordpress/). Ele mostra, passo a passo, como montar um blog com Hugo, GitHub e Cloudflare sem gastar nada, e também é honesto sobre os limites: para loja virtual, área de membros ou site muito interativo, o WordPress (ou algo parecido) ainda faz mais sentido.

## Então, a era WordPress acabou?

Para a web como um todo, não. O WordPress ainda vai seguir firme por muitos anos, e para muita gente ele continua sendo a melhor escolha.

Mas, para um blog pessoal como este, que basicamente publica texto, ficou difícil justificar um servidor executando código e um banco de dados a cada visita, além da rotina de atualizações e sustos. Aqui, a era WordPress chegou ao fim. Que venham os próximos 20 anos.

E você, ainda usa WordPress? Já pensou em migrar? Conta aí nos comentários, que agora funcionam de um jeito novo.
