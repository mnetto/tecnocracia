---
title: "Pra vc amore – Arquivo malicioso com carinho"
slug: "pra-vc-amore-arquivo-malicioso-com-carinho"
date: 2007-05-26T18:02:55-03:00
lastmod: 2013-11-26T21:45:00-03:00
description: "Uma mensagem bastante usual e que faz muito efeito entre adolescentes e curiosos. Mensagem mal escrita (pode ser confundido com “miguxês”), enviada como…"
categories: ["sec"]
tags: ["Amor", "Amore", "Fotos", "Trojan"]
wpId: 1413
comments: false
---

Uma mensagem bastante usual e que faz muito efeito entre adolescentes e curiosos. Mensagem mal escrita (pode ser confundido com “miguxês”), enviada como se fosse de algum serviço de webcards ( cartoes @ yahoo.com.br ) e com uma imagem (bonita) para ser clicada e levada a fotos do remetente. Alguns fatores para identificação fácil da balela:

- Apesar de tentar se fazer passar por um serviço de webcards, a mensagem não simula um sistema de envios, o layout é tosco, contém erros de português e não oferece “códigos” ou “url em texto”, nem os dados do destinatário.
- O link oferecido na imagem é de um servidor na Rússia – http&#58;//www&#46;foto1jpg.pochta.ru – e aponta um arquivo para download com extensão executável ( .com ).

O antivirus não acusou problemas, mas uma simples edição do código fonte apontou fatores maliciosos presentes no arquivo, que na verdade é um programa feito em Delphi (executa apenas em Windows), muito provavelmente um Trojan do tipo Banker (rouba dados bancários), muito comum em mensagens como essa.

### Mensagem original (screenshot)

<p><img loading="lazy" decoding="async" title="SCAM - pra vc amore" src="" border="0" alt="SCAM - pra vc amore" width="500" height="347" /></p>

### Mensagem original (texto)

> De: cartoes&#64;yahoo.com.br \[mailto:cartoes&#64;yahoo.com.br\]\
> Enviada em: sábado, 26 de maio de 2007 19:35\
> Cc: cartoes&#64;yahoo.com.br\
> Assunto: pra vc amore
>
> Adorei as Fotos Que Mi Mandou!!!\
> espero que goste essa foto\
> nossa guardei com todo carinho\
> do mundo
>
> CLIC NA IMAGEM PRA V FOTOS
>
> <p><cite>Mensagem original recebida em 26/05/2007</cite></p>
