---
title: "CAPTCHA reverso ou negativo. Protegendo-se contra SPAMs"
slug: "reverse-captcha-ou-negativo-protegendo-se-contra-spams"
date: 2009-03-01T12:23:23-03:00
lastmod: 2013-11-26T21:16:05-03:00
description: "CAPTCHA é um acrônimo do inglês Completely Automated Public Turing Test To Tell Computers and Humans Apart que identifica sistemas automatizados de…"
categories: ["internet", "sec"]
tags: ["Anti-SPAM", "CAPTCHA", "desenvolvimento", "Internet", "Programação", "Reverse CAPTCHA", "spam"]
wpId: 563
comments: false
---

**CAPTCHA** é um acrônimo do inglês *Completely Automated Public Turing Test To Tell Computers and Humans Apart* que identifica sistemas automatizados de diferenciação de humanos e máquinas. Ele serve para evitar SPAM, **automatização de consultas de sistemas terceiros**, chupação de conteúdo online, etc. A idéia principal do CAPTCHA é exibir um desafio que apenas um ser humano seja capaz de resolver, barrando um computador.

<p style="text-align: center;"><img loading="lazy" decoding="async" class="size-full wp-image-564 aligncenter" title="captcha-registrobr-fail" src="/wp-content/uploads/2009/03/captcha-registrobr-fail.gif" alt="captcha-registrobr-fail" width="396" height="250" /></p>

Os mecanismos mais conhecidos são as exibições de uma **imagem contendo uma sequência alfanumérica** para que seja transcrita em uma caixa de texto normal. Depois que os robôs se tornaram capazes de “ler” imagens, os CAPTCHAs tem se adequado, tornando-se um pouco mais complexos, desde colocando imagens borradas (que dificultam até a leitura humana. #FAIL) até escrevendo desafios, como os do Registro.BR. Exemplos: Quais os caracteres em amarelo? Quais dos caracteres não são consoantes? Quais dos caracteres são números? Infelizmente, no caso do Registro.br, existe um link direto para consultas sem passar pelo CAPTCHA! #FAIL2.

### A lógica do CAPTCHA

<p><img loading="lazy" decoding="async" class="alignright size-full wp-image-565" title="captcha-sample-01" src="/wp-content/uploads/2009/03/captcha-sample-01.gif" alt="captcha-sample-01" width="310" height="150" srcset="/wp-content/uploads/2009/03/captcha-sample-01.gif 310w, /wp-content/uploads/2009/03/captcha-sample-01-300x145.gif 300w" sizes="auto, (max-width: 310px) 100vw, 310px" />Ao acessar uma página de formulário, qualquer visitante (um ser humano ou um robô indexador) pode preenchê-lo e enviar os dados para o destinatário. Como a maioria desses formulários é de contato por e-mail, isso acaba sendo mais uma <strong>porta de entrada para SPAM</strong>, potencializado pelo poder computacional, através dos robôs.</p>

Quando existe um CAPTCHA no formulário, as chances dessa mensagem SPAM ser barrada é muito grande e depende da complexidade do mecanismo. O robô preenche o campo necessário do CAPTCHA e **o sistema checa se esse valor preenchido é o correto**, o que ele disponibilizou para consulta. Isso é controlado por sessão ou cookies criptografados.

Dependendo do CAPTCHA, ele pode exibir uma mensagem de erro ou simplesmente ignorar a mensagem, evitando que lixo seja encaminhado por e-mail ou gravado em um banco de dados de suporte, por exemplo.

### O problema do CAPTCHA que é resolvido pelo CAPTCHA REVERSO

<p><img loading="lazy" decoding="async" class="alignright size-full wp-image-566" title="captcha-scrambled" src="/wp-content/uploads/2009/03/captcha-scrambled.gif" alt="captcha-scrambled" width="230" height="330" srcset="/wp-content/uploads/2009/03/captcha-scrambled.gif 230w, /wp-content/uploads/2009/03/captcha-scrambled-209x300.gif 209w" sizes="auto, (max-width: 230px) 100vw, 230px" />Cada vez que os robôs melhoram a sua tecnologia e conseguem identificar as imagens, a solução mais imediata é detonar um pouco mais a visualização dessas imagens, pra dificultar a leitura por uma máquina. O grande problema é que, <strong>muitas vezes, nem nós, os humanos, conseguimos decifrar os caracteres</strong> que nos mostram e ficamos impedidos de utilizar aquele sistema ou formulário.</p>

A utilização de um CAPTCHA REVERSO é perfeita para esses casos, pois além de ser **limpa e não intrusiva**, não penaliza os humanos, só as máquinas.

Com essa solução, nós inserimos um campo texto qualquer, com um nome genérico e escondemos ele via JavaScript ou CSS. Como a grande maioria dos usuários possui essa tecnologia disponível e habilitada e os robôs não, **somente os robôs verão e preencherão o campo genérico**. No lado do servidor, como sabemos que o campo não será exibido e preenchido por humanos, **ignoramos toda e qualquer submissão que venha com tal campo não-nulo**.

Qual o problema que isso pode gerar? Aqueles usuários que por algum motivo **não utilizam um navegador que suporte CSS ou JavaScript** (acredite, são poucos, mas existem) irão ver o campo. Como resolver? Colocar junto ao mesmo, **um texto dizendo que o campo abaixo não deve ser preenchido**. 😉

Existem vários programinhas prontos, extensões de linguagens, etc., que geram o mecanismo automaticamente, mas não encontrei um plugin de WordPress para isso. Se você conhece, por favor, indique aqui nos comentários. Ou quem sabe você não esteja disposto a fazer um? 😉
