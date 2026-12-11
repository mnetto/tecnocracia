---
title: "WordPress sob ataque"
slug: "wordpress-sob-ataque"
date: 2013-04-12T21:31:43-03:00
lastmod: 2013-11-26T20:39:07-03:00
seoTitle: "WordPress sob ataque brute force. Como proteger seu WordPress"
description: "O WordPress está sofrendo um mega ataque de brute force mundialmente. Saiba como proteger seu WordPress de ataques desse tipo."
categories: ["internet", "sec"]
tags: ["Admin", "Ataque", "Brute Force", "Força Bruta", "segurança", "Tecnocracia.Net", "wordpress"]
wpId: 1218
comments: false
---

<p><img loading="lazy" decoding="async" class="aligncenter size-full wp-image-1219" alt="WordPress Brute Force" src="/wp-content/uploads/2013/04/wordpress-brute-force.jpg" width="660" height="250" srcset="/wp-content/uploads/2013/04/wordpress-brute-force.jpg 660w, /wp-content/uploads/2013/04/wordpress-brute-force-300x113.jpg 300w" sizes="auto, (max-width: 660px) 100vw, 660px" /></p>

Segundo relatos de grandes provedores de infraestrutura e hospedagem, como o [HostGator](http://blog.hostgator.com/2013/04/11/global-wordpress-brute-force-flood/ "Global WordPress brute force attack") e o [CloudFlare](http://blog.cloudflare.com/patching-the-internet-fixing-the-wordpress-br "Patching the Internet in real time"), está acontecendo um enorme ataque a sites movidos a WordPress em toda a Internet. A técnica conhecida como **Brute Force Attack**, utiliza o método de “tentativa e erro” para tentar descobrir senhas simplesmente “chutando-as” (óbvio, com a utilização de enormes dicionários e muitos computadores, isso fica muito mais fácil e rápido).

Foi divulgado o número de **90.000 IPs** trabalhando para tentar invadir as **áreas administrativas de sites em WordPress**. Da maneira mais simples, o sistema tenta acessar a área wp-admin e efetuar o login com o usuário “*admin*” que é setado por padrão em toda nova instalação do CMS.

Como são requisições comuns de login e de forma **distribuída**, fica impraticável fazer o controle manual das tentativas e bloqueá-las, no entanto, algumas precauções podem ser tomadas para evitar grandes tragédias.

## Como proteger seu WordPress

Se o seu usuário administrador do seu site/blog é “*admin*“, você está fazendo isso errado. Como um login padrão, todo e qualquer ataque de brute force vai tentar esse login. Mesmo que sua senha seja forte (em sua opinião), se o atacante já sabe seu login, a metade do esforço já tem retorno. **Mude imediatamente seu login**.

**Use senhas fortes**. Não importa o quanto o nome da sua professora do jardim de infância seja um segredo mantido por poucos, ele pode estar no dicionário de ataque. Então, o melhor a fazer é setar uma senha grande, que misture letras (maiúsculas e minúsculas), números e caracteres especiais. Dizem que uma senha com até 11 caracteres pode ser quebrada facilmente, então, adicione um ou dois ;-).

**Proteja a sua área administrativa**. Se você acessa o seu site apenas de um IP, seja ele fixo ou raramente mude, você pode fechar o seu admin para outros IPs diferentes do seu. Pode também restringir o acesso por horário (evitar que seja invadido durante seu sono, é uma boa). Mas cuidado para não ficar preso do lado de fora, vai dar mais trabalho depois.

**Bloqueie tentativas erradas de senha**. Você sabe sua senha, certo? É muito difícil errar, ok? Então, bloqueie quem tentar fazer login em sua conta e errar a senha por, digamos, 3 vezes consecutivas. Novamente, cuidado pra não bloquear você mesmo. Certifique-se de que o bloqueio pode ser desfeito de alguma maneira fácil depois.

## Dica de plugin de segurança

O plugin que eu mais indico para segurança é o **[WP Better Security](http://wordpress.org/extend/plugins/better-wp-security/ "WP Better Security WordPress Plugin")**. Primeiro porque ele é bem abrangente no quesito segurança, com várias opções que automatizam as tarefas mais punk, como mudar o wordpress de pasta, por exemplo. Segundo porque ele é atualizado com frequência e até o momento não teve vulnerabilidades expostas, como outros plugins que já ouvi falar.

Ainda utilizando um plugin, cuidado ao configurá-lo e leia bem as dicas que ele mesmo dá durante o processo. Você pode segurar tanto o blog, que ninguém consiga acessá-lo.

## Ok, preciso de ajuda profissional

Você não tem conhecimento técnico algum e tem medo de ficar fuçando em plugins? Você precisa de ajuda profissional. Nós da **[Tecnocracia.Net](http://tecnocracia.net "Desenvolvimento e Otimização WordPress")** podemos te ajudar. [Entre em contato direto de nosso site](http://tecnocracia.net/contato/ "Entre em contato com a Tecnocracia.Net"), com seu pedido de socorro.

Abraço e boa sorte
