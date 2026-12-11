---
title: "Multifactor Authentication na DreamHost"
slug: "multifactor-authentication-na-dreamhost"
date: 2012-06-07T17:38:18-03:00
lastmod: 2013-05-29T15:40:14-03:00
description: "A DreamHost, um dos webhostings mais conhecidos e utilizados na blogosfera brasileira (e lá fora também), implementou por esses dias a Autenticação Múltipla (numa tradução livre de Multifactor Authenticator) em seu painel de controle."
categories: ["mobile"]
tags: ["App", "DreamHost", "Google", "Google Authenticator", "Mobile", "segurança"]
wpId: 1119
comments: false
---

<p><img loading="lazy" decoding="async" class="alignright size-full wp-image-1128" title="google-authenticator-logo" src="/wp-content/uploads/2012/06/google-authenticator-logo.png" alt="google-authenticator-logo" width="256" height="256" srcset="/wp-content/uploads/2012/06/google-authenticator-logo.png 256w, /wp-content/uploads/2012/06/google-authenticator-logo-150x150.png 150w" sizes="auto, (max-width: 256px) 100vw, 256px" />A <strong>DreamHost</strong>, um dos <a title="Hospedagem de Sites e Blogs" href="/hospedagem/" target="_blank">webhostings mais conhecidos e utilizados</a> na blogosfera brasileira (e lá fora também), implementou por esses dias a Autenticação Múltipla (numa tradução livre de <em>Multifactor Authenticator</em>) em seu painel de controle. Em parte isso se deve a um dos últimos episódios de hacking envolvendo a DreamHost, quando seus usuários tiveram suas senhas de painel expostas a um grupo invasor e rapidamente a DH agiu de forma corretiva. Essa é uma ação preventiva.</p>

Tendo em vista [uma invasão ainda mais recente envolvendo o LinkedIN](http://tecnoblog.net/103492/senhas-linkedin-vazam/ "Senhas do LinkedIN vazam : Tecnoblog") (unsalted passwords, LinkedIN? Really?), qualquer iniciativa de tornar o processo de login um pouco mais seguro, é sempre válida. E no caso da DH, a solução adotada foi o uso de um token virtual em forma de aplicativo mobile. O escolhido foi o Google Authenticator.

## O que é o Google Authenticator e como utilizá-lo

Você provavelmente utiliza em seu acesso ao Internet Banking alguma forma de autenticação secundária, seja através de um cartão de códigos (bizarro) ou um token eletrônico em forma de chaveiro. Alguns bancos já possuem token eletrônico, em forma de aplicativo móvel e/ou extensão do browser. Nada mais é que um gerador automático e temporal de senhas dinâmicas. Uma segunda senha que só quem sabe é quem tem acesso ao token.

O *Google Authenticator App* é um desses geradores, que possui duas formas de apresentar os códigos: em forma de contador, em que cada vez que você utiliza ele gera um código, e temporal, que muda o código a cada intervalo de tempo, bem pequeno, sendo assim mais seguro.

O aplicativo é multiplataforma. Existem versões para iOS, Android, BlackBerry e Windows Phone, abrangendo praticamente todo o mercado mobile e por isso, a opção mais adequada a ser adotada pela DreamHost. Para baixá-lo, apenas acesse sua loja de aplicativos mobile de costume e busque pelo nome – ou [acesse a wiki da DH](http://wiki.dreamhost.com/Google_Authenticator "Wiki DreamHost : Google Authenticator") e veja os endereços.

Após a instalação do aplicativo, basta clicar no “+” e criar uma nova autenticação com o site escolhido. No passo a passo abaixo, aprenda como criar uma autenticação secundária no seu painel da DreamHost.

## Utilizando o Google Authenticator no painel da DreamHost

**1. Primeiro passo, após baixar o seu aplicativo no telefone, é clicar no “+” para adicionar uma nova autenticação, conforme imagem abaixo.**

<p><img loading="lazy" decoding="async" class="aligncenter size-full wp-image-1120" title="Tela inicial do Google Authenticator" src="/wp-content/uploads/2012/06/google-authenticator-first.png" alt="Tela inicial do Google Authenticator" width="320" height="480" srcset="/wp-content/uploads/2012/06/google-authenticator-first.png 320w, /wp-content/uploads/2012/06/google-authenticator-first-200x300.png 200w" sizes="auto, (max-width: 320px) 100vw, 320px" /></p>

2\. Agora faça o login normal em seu painel de controle da DreamHost, clique na aba esquerda <strong>*Security*</strong> ([link](https://panel.dreamhost.com/index.cgi?tree=billing.secure "Security Settings : DreamHost Panel")) e role a tela até a seção <strong>*Multifactor Authentication*</strong>. Digite sua senha do painel e clique em <strong>*Get Started*</strong>.

<p><img loading="lazy" decoding="async" class="aligncenter size-full wp-image-1123" title="Multifactor Authentication Setup" src="/wp-content/uploads/2012/06/multifactor-screen1.png" alt="Multifactor Authentication Setup" width="680" height="196" srcset="/wp-content/uploads/2012/06/multifactor-screen1.png 680w, /wp-content/uploads/2012/06/multifactor-screen1-300x86.png 300w" sizes="auto, (max-width: 680px) 100vw, 680px" /></p>

3\. **Scaneie o [*QR Code*](/qr-code-o-codigo-de-barras-20-e-2d/ "QR Code – o código de barras 2.0 (e 2D)")** gerado na tela da DreamHost através da opção <em>**Scan Barcode**</em>, em seu aplicativo *Google Authenticator*. Clique no botão e direcione a câmera do seu celular para a tela do computador, posicionando o *QR Code* dentro do quadrado. Se não tiver câmera ou estiver com defeito, digite o código gerado pelo aplicativo (*Secret Key*).

<p><img loading="lazy" decoding="async" class="aligncenter size-full wp-image-1125" title="Multauth2" src="/wp-content/uploads/2012/06/Multauth2.jpeg" alt="Multauth2" width="492" height="276" srcset="/wp-content/uploads/2012/06/Multauth2.jpeg 492w, /wp-content/uploads/2012/06/Multauth2-300x168.jpg 300w" sizes="auto, (max-width: 492px) 100vw, 492px" /></p>

4\. Digite o **código de 6 dígitos** que aparecerá em sua tela do celular, na caixa de texto logo abaixo do QR Code do painel da DreamHost. Após isso clique em <em>**Activate!**</em> e a tela abaixo aparecerá no seu painel.

<p><img loading="lazy" decoding="async" class="aligncenter  wp-image-1124" title="multifactor-success" src="/wp-content/uploads/2012/06/multifactor-success.png" alt="multifactor-success" width="650" height="84" srcset="/wp-content/uploads/2012/06/multifactor-success.png 861w, /wp-content/uploads/2012/06/multifactor-success-300x39.png 300w" sizes="auto, (max-width: 650px) 100vw, 650px" />5. Agora, para fazer o login novamente em seu painel da DreamHost, você deverá abrir o aplicativo <em>Google Authenticator</em> e <strong>inserir o código que aparece ao lado da conta</strong>, na tela de login do painel. Imagens abaixo para ilustrar.</p>

<p><img loading="lazy" decoding="async" class="aligncenter size-full wp-image-1121" title="Como usar o Google Authenticator" src="/wp-content/uploads/2012/06/google-authenticator-use.png" alt="Como usar o Google Authenticator" width="320" height="480" srcset="/wp-content/uploads/2012/06/google-authenticator-use.png 320w, /wp-content/uploads/2012/06/google-authenticator-use-200x300.png 200w" sizes="auto, (max-width: 320px) 100vw, 320px" /></p>

<p><img loading="lazy" decoding="async" class="aligncenter  wp-image-1122" title="Multifactor Login" src="/wp-content/uploads/2012/06/multifactor-login.png" alt="Multifactor Login" width="650" height="336" srcset="/wp-content/uploads/2012/06/multifactor-login.png 675w, /wp-content/uploads/2012/06/multifactor-login-300x155.png 300w" sizes="auto, (max-width: 650px) 100vw, 650px" /></p>

## Usando o Google Authenticator para outras finalidades

Gostou? Você pode utilizar o mesmo aplicativo em outros lugares, criando uma autenticação para cada aplicativo. Por exemplo:

1. Incremente a segurança de seu [blog em WordPress](http://tecnocracia.net "Criação de Blogs Profissionais") com um [plugin do Google Authenticator](http://wordpress.org/extend/plugins/google-authenticator/ "WordPress Plugin Google Authenticator")
2. Use-o em sua [Conta Google](https://accounts.google.com/SmsAuthConfig "Configurando Google Authenticator numa conta Google")
3. Proteja seu gerenciador de senhas [LastPass](http://helpdesk.lastpass.com/security-options/google-authenticator/ "LastPass + Google Authenticator")
