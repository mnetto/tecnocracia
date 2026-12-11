---
title: "Equipe Windows Live! Urgente Aviso de Suspensão do Serviço Windows Live"
slug: "equipe-windows-live-urgente-aviso-de-suspensao-do-servico-windows-live"
date: 2010-02-03T10:49:23-03:00
lastmod: 2013-11-26T21:05:55-03:00
description: "Mensagem esquizofrênica tenta (muito mal) enganar o usuário oferecendo uma passagem aérea da Gol de presente, para instalar trojan banker e roubar senhas."
categories: ["sec"]
tags: ["Gol", "Passagem", "Presente", "promoção", "Trojan", "Windows-Live"]
wpId: 1526
comments: false
---

Esse phishing é facilmente detectável e portanto menos perigoso que os demais, mas vale a menção no site para evitar que os mais incautos caiam, por falta de atenção nos detalhes. Veja só as falhas cometidas pelos golpistas ao enviar esse e-mail malicioso:

1. Primeiro, note o caráter esquizofrênico da mensagem, que apresenta no título do e-mail um “aviso de suspensão do Windows Live” e no corpo da mensagem uma “promoção” que é um “presente” ao mesmo tempo. Ué, é promoção de passagens, ou é um presente (passagem grátis) da Gol?
2. Porcamente escrito, o texto da mensagem é confuso e contém erros de português, o que dá ainda mais a dica de que não foi enviada pela Gol, mas por algum analfabeto com vontade de faturar um troco com os desavisados.
3. Ok, digamos que você tenha inclinação a “pagar pra ver”, mesmo não tendo seu nome em nenhum lugar da mensagem, mesmo com o remetente da mensagem sendo você mesmo (!) e o e-mail de envio seja com domínio “brasil.com” (!!). Daí você clica no tal “formulário”, que na verdade leva para um arquivo no endereço “*http&#58;//www&#46;prestacional.com/promocao_gol/codigo_gol.pdf*“. O seu navegador vai pedir pra baixar um arquivo, não com extensão PDF, mas SCR (executável pelo Windows).

Segundo o site [VirusTotal](http://www.virustotal.com/pt/analisis/6491840a00e25efc1666295eb8dd57a805bdf92e080bebfeb629e3fe6a171630-1265203454 "Trojan Banker detectado : VirusTotal"), o arquivo é potencialmente um trojan banker, um malware que se instala na máquina da vítima com o intuito de roubar dados sensíveis, como senhas de banco. A dica é ter um antivírus atualizado em seu computador, mas primordialmente, não confiar em links de e-mails, não baixar arquivos de fontes desconhecidas e não executar arquivos.

## Mensagem original (screenshot)

<p><img loading="lazy" decoding="async" class="aligncenter size-full wp-image-318" title="presente-gol" src="http://balela.info/wp-content/uploads/2010/02/presente-gol.png" alt="" width="503" height="543" /></p>

## Mensagem original (texto)

> De: *seu&#64;email.aqui* &lt;communications_msn_cs_ptbr&#64;atualiza.brasil.com>\
> Assunto: Equipe Windows Live!&nbsp;&nbsp; Urgente Aviso de Suspensão do Serviço Windows Live\
> Data: 3 de fevereiro de 2010 02:56:23 BRST
>
> Parabéns! A Gol Linhas Aéreas te presenteou com uma viagem pra qualquer lugar\
> do País. Pegue imediatamente o código gerado para a emissão da passagem, prazo\
> máximo de 24: para a espiração do código, mais informações no formulário a baixo.
>
> <p><em>http://www.voegol.com.br/promocao/voemais/formulario.html (link removido)<br />
> </em></p>
>
> <p><cite>Mensagem recebida por e-mail em 3/2/2010</cite></p>
