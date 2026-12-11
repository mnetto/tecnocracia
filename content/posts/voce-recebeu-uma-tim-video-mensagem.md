---
title: "Você recebeu uma Tim Vídeo Mensagem"
slug: "voce-recebeu-uma-tim-video-mensagem"
date: 2007-05-26T18:55:09-03:00
lastmod: 2013-11-26T21:44:39-03:00
description: "Falsa mensagem atribuída à TIM utiliza simulação e recebimento de Video Mensagem para instalar trojan banker e roubar senhas dos usuários"
categories: ["sec"]
tags: ["celular", "Download", "MMS", "SMS", "TIM", "Torpedo", "Trojan", "Video-Mensagem"]
wpId: 1415
comments: false
---

O serviço **Video Mensagem** da TIM utiliza o protocolo **MMS** – Multimedia Message Service da telefonia celular para trocar videos de até 10 segundos entres celulares ou até 30 segundos com e-mails. Essa possibilidade de se enviar um vídeo do celular para um endereço de e-mail abre o precedente para confundir o recipiente, pois o e-mail pode ser legítimo. No entanto, a balela da simulação pode ser reconhecido da seguinte forma:

- O emissor do e-mail não é a **TIM** (apesar do campo From estar definido como tim&#64;tim.com.br, o emissor (Sender) é “Unprivileged User &lt;nobody&#64;nasz-bocian.pl>”, ou seja, um usuário de sistema de um serviço de envio de e-mails via web, hospedado num servidor na Polônia.
- O vídeo não veio no anexo da mensagem, como o serviço da TIM faz.
- O link para download do vídeo na verdade aponta para um **arquivo executável** pelo Windows como se fosse um protetor de tela (extensão .scr). O endereço obviamente não é dentro do domínio da TIM (uma das versões aponta para : http&#58;//h1.ripway.com/diamba/).

### Mensagem original “Você recebeu uma Tim Vídeo Mensagem”

<p><img loading="lazy" decoding="async" class="aligncenter size-full wp-image-598" title="Você recebeu uma TIM video mensagem" src="http://balela.info/wp-content/uploads/2007/05/tim-video-mensagem.png" alt="Você recebeu uma TIM video mensagem" width="508" height="295" /></p>

### Mensagem texto “Você recebeu uma Tim Vídeo Mensagem”

> Subject: **Você recebeu uma Tim Vídeo Mensagem**\
> Sender: Unprivileged user &lt;nobody&#64;nasz-bocian.pl>\
> From: &lt;timvideos&#64;tim.com.br>\
> Cc: timvideos&#64;tim.com.br\
> Date: Thu, 3 May 2007 01:27:28
>
> Olá, Você acaba de receber uma **Tim Video Mensagem** de número 985545\
> Para ver a Mensagem Clique abaixo em ver.
>
> TIM Video Mensagem ( VER ) (link malicioso removido)\
> TIM LTDA www&#46;tim.com.br
>
> <p><cite>Mensagem original enviada em 03/05/2007</cite></p>
