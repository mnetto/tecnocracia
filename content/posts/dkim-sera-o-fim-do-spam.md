---
title: "DKIM. Será o fim do SPAM?"
slug: "dkim-sera-o-fim-do-spam"
date: 2007-05-25T09:55:52-03:00
lastmod: 2013-11-26T21:45:09-03:00
description: "Não, caros leitores. Não será o fim, mas certamente estamos caminhando em alguma direção. O DKIM – DomainKeys Identified E-mail – não é a primeira e nem…"
categories: ["internet", "sec"]
tags: []
wpId: 116
comments: false
---

[<img loading="lazy" decoding="async" src="http://images.jacotei.com.br/grd/249304.jpg" title="AntiSpam" alt="AntiSpam" align="right" border="0" height="165" width="165" />](http://www.jacotei.com.br/mod.php?module=jacotei.comparacao&prodid=249304&af=2173&catid=940 "Compare preços de Norton AntiSpam")Não, caros leitores. Não será o fim, mas certamente estamos caminhando em alguma direção.

O **DKIM – DomainKeys Identified E-mail** – não é a primeira e nem será a última iniciativa tomada por grandes empresas ou organizações civis no combate í&nbsp; praga do SPAM (e Phishing). Antes disso já tomamos conhecimento do [**SPF – Sender Policy Framework**](http://www.openspf.org "SPF - Sender Policy Framework [en]"), do [**CSV – Certified Server Validation**](http://mipassoc.org/csv/ "CSV - Certified Server Validation [en]") e até a **Microsoft** já falou sobre o seu projeto [**Sender ID**](http://arstechnica.com/news.ars/post/20070419-microsofts-sender-id-hits-new-milestone-for-stopping-spam.html "ArsTechnica.com : Microsoft Sender ID [en]"). A diferença é que o DKIM está tendo uma [boa aceitação](http://www.techshout.com/security/2007/24/new-standard-combating-email-fraud-and-phishing-being-adopted-by-sendmail/ "TechShout : DKIM being adopted by Sendmail [en]") entre os técnicos e sendo [proposto como padrão](http://www.ietf.org/rfc/rfc4871.txt "IETF : RFC4871 - DKIM [en]") pelo [**IETF – Internet Engineering Task Force**](http://ietf.org "IETF - Internet Engineering Task Force [en]").

O DKIM, apesar do nome interessante não passa de um método de white/black lists, ou seja, entre os servidores que o adotarem as mensagens serão individualmente assinadas e validadas de acordo com listas internacionais de domínios “do mal”. Aqueles que estiverem na listinha de “bons moços” vão passar numa boa, o restante vai pro saco, automaticamente identificadas como spam ou fraude.Â&nbsp; Um SERASA ou SPC dos e-mails, diga-se dessa forma.

O grande problema dessa metodologia é a identificação falsa de uma mensagem legítima como fraudulenta, o chamado “**falso positivo**“. E estamos sujeitos a isso de forma sistemática, pois essas implementações exigem certos padrões a serem seguidos nas configurações dos servidores que podem deixá-lo exposto a esse rótulo caso não sejam seguidos. Da mesma forma que hoje funciona o SPF. Se todos os servidores do mundo o utilizassem, já teríamos reduzido sensivelmente o problema.

Deixando clara a minha opinião, não adianta criarmos padrões se eles não forem adotados em massa (óbvio). Se determinado \[BP:97\]servidor\[/BP\] não adota, não circula mensagens na \[BP:124\]Internet\[/BP\] e pronto. O padrão simples é o pré-cadastro de servidores SMTP numa lista mundial de “autorização”, que seria monitorada constantemente. Saiu da linha, sai da lista – que é mais ou menos como funciona o DKIM e outras tantas iniciativas anti-spam que vieram antes. Mas para isso funcionar, todo o mundo precisa adotá-lo, aliás, todo o mundo tem que ser obrigado a adotá-lo, que tal ?

Viva o DKIM ou qualquer outro mecanismo que seja efetivamente adotado como um padrão obrigatório! Morte ao SPAM e outras pragas que circulam pela rede.

\[BL\]Servidor:97, Internet:124, E-Mail:215, SPAM:940, Anti-Virus:940\[/BL\]
