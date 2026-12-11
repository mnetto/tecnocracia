---
title: "Twittaí – um plugin WordPress que publica seus posts no Twitter"
slug: "twittai"
date: 2009-05-24T19:08:31-03:00
lastmod: 2009-07-19T20:03:05-03:00
description: "O Twitter já deixou de ser um fenômeno para se estabelecer como uma nova forma de comunicação da Internet. Cada um faz dele o uso que bem entende, desde…"
categories: ["internet"]
tags: ["Download", "is.gd", "Migre.me", "plugin", "TinyURL", "Twittaí", "Twitter", "wordpress"]
wpId: 630
comments: false
---

<p><img loading="lazy" decoding="async" class="alignright size-full wp-image-631" title="wordpress twitter" src="/wp-content/uploads/2009/05/picture-1.png" alt="wordpress twitter" width="206" height="200" />O <strong>Twitter</strong> já deixou de ser um fenômeno para se estabelecer como uma nova forma de comunicação da Internet. Cada um faz dele o uso que bem entende, desde apenas dizer o que está fazendo (<em>booooring</em>) até fazer de conta que é MSN ou IRC (<em>unfollow</em>), passando pelo chato que não tem o que fazer a não ser encher o saco alheio (<em>block</em>).</p>

Como blogueiro, o **Twitter** se mostrou um espaço interessante para anunciar novos posts, leituras, videos, curiosidades, etc. Quem gosta do que você compartilha, te segue, quem não gosta, deixa de seguir e todos vivem felizes para sempre.

Como o Twitter tem dado bons resultados para links enviados, decidi automatizar o processo e encontrei um plugin do WordPress muito bom: [Twitter Updater](http://www.firesidemedia.net/dev/software/wordpress/twitter-updater/ "Twitter Updater"). O problema é que ele não funcionava direito nas versões mais novas e só tinha o TinyURL como redutor de links. Decidi fazer umas alterações e acabou surgindo o **Twittaí**.

## Funcionalidades do Twittaí

- Interface totalmente em português;
- Mensagens configuráveis para 4 situações: a. criando um novo rascunho; b. atualizando um rascunho; c. publicando um novo post; e d. atualizando um post publicado;
- Usuário escolhe em quais situações ele quer atualizar o Twitter;
- Possibilidade de utilizar oÂ&nbsp; [Migre-Me](http://migre.me "Migre-me"), is.gd ou TinyURL para encurtar URLs do post (usuário escolhe);
- Espaço para utilização de variáveis de rastreamento (para contabilizar visitas);
- Funciona nas versões 2.7+ do WordPress;
- Possui bloqueios de segurança, para evitar twitts indesejados (posts privados, por exemplo);
- Posts agendados só são tuitados ao serem publicados.

Nessa primeira versão, a idéia principal foi traduzir a interface, fazê-lo funcionar na versão 2.7 do WP e utilizar o [migre.me](http://migre.me "Migre-me"), do meu amigo [Jonny Ken](http://infopod.com.br "InfoPod"), como encurtador padrão, mas acabei tendo algumas idéias para melhorar o plugin, por conta disso, mudei o nome da minha versão, para poder seguir uma linha de desenvolvimento paralela í&nbsp; do Twitter Updater, sem atrapalhá-la.

O plugin é **gratuito**, você pode baixar e usar da forma que quiser. Se fizer alguma atualização que ache interessante compartilhar, deixe um comentário.

## Download do plugin Twittaí versão 1.1.1

\[download#3\]

<p><strong> </strong></p>

## Como instalar o Twittaí

- Descompacte o arquivo baixado dentro da sua pasta wp-content/plugins;
- Faça upload da pasta twittai para o mesmo diretório, em seu servidor;
- Ative o plugin em sua interface administrativa e procure o nome do plugin na seção Ferramentas (Tools);
- Configure no final da página o seu login e senha de sua conta Twitter;
- Verifique as mensagens padrão configuradas e edite-as ao seu próprio gosto.

## Como utilizar o Twittaí

Se você tiver instalado e configurado corretamente, a utilização é automática. Você não precisa fazer nada especial ao criar / editar um novo post. De acordo com o que você escolheu, ao salvar um post o plugin entrará em ação e atualizará seu Twitter automagicamente.

Curtiu? Deixa um comentário dizendo o que achou e dando dicas e sugestões para melhorias.

**UPDATE (03/06/2009)**: A versão 1.1 vem com uma correção de bug que impede que posts agendados sejam tuitados antes da sua publicação; além disso, foi adicionado o **is.gd** como encurtador de urls.

**UPDATE (19/07/2009):** O bug que fazia com que os posts no Twitter fossem duplicados em algumas situações foi corrigido nessa versão. Se não quiser baixar e instalar tudo novamente, apenas copie a linha 32 do arquivo twittai.php.
