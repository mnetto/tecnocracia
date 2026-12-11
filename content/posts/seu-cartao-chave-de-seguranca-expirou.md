---
title: "Seu Cartão Chave de Segurança Expirou"
slug: "seu-cartao-chave-de-seguranca-expirou"
date: 2009-12-08T10:03:04-03:00
lastmod: 2013-11-26T21:07:03-03:00
description: "Falsa atualização de Cartão Chave de Segurança do Bradesco, instala software malicioso em máquina da vítima para roubar senhas bancárias."
categories: ["sec"]
tags: ["atualização", "Banco", "Bloqueio", "Bradesco", "cartão", "Chave de Segurança", "Internet Banking", "Recadastramento"]
wpId: 1519
comments: false
---

Esse é um exemplo de como esse tipo de golpe pega muita gente. Recebi dois modelos de uma mesma balela, um deles dizendo que o *link* estava recebendo muitos acessos simultâneos e por esse motivo poderia apresentar instabilidades. Nesse caso, eles oferecem um *link alternativo*, ou seja, um outro site hospeda o conteúdo do golpe, para balancear o número de vítimas. Eles estão ficando audaciosos, não?

A mensagem em questão trata-se de um *phishing scam*, uma mensagem que simula um ambiente do qual o usuário confie – no caso, um banco – para enganá-lo ao ponto de baixar um programa malicioso (nesse caso um *trojan*) em seu computador e assim poder roubar senhas bancárias (*trojan* do tipo *banker*, como a maioria hoje é) e acessar indevidamente as contas das vítimas. A ironia aqui, é que a mensagem diz que o procedimento vai deixar o acesso ao *Internet Banking* mais seguro.

Mas você não precisa cair nessa, certo? Existem diversos pontos que podem identificar a mensagem como sendo falsa. Fique atento:

- Primeiro, vamos às obviedades da mensagem genérica, ok? Você é **cliente do Bradesco**? Possui Cartão Chave de Segurança? Sua conta é antiga ao ponto de você acreditar que o tal cartão tenha expirado? Se sua resposta for negativa para qualquer uma das alternativas, você deveria deixar de ler o tal *e-mail* imediatamente.
- Ok, você é cliente do Bradesco e está inseguro quanto ao tal cartão. Responda: o banco já lhe enviou *e-mail* parecido anteriormente? O *e-mail* foi enviado com **seu nome no destinatário**? A mensagem em si possui o seu nome ou algum outro identificador sensível (número da conta, número do cartão, seu CPF talvez?) que o faça acreditar que o *e-mail* é real?
- Beleza, você chegou até aqui ainda em dúvida, vou direto ao ponto. Você acha, de verdade, que o banco, uma instituição que deve zelar por sua segurança e criou um cartão extremamente <span style="text-decoration: underline;">chato de ser utilizado</span> justamente para garantir que você pense antes de entrar em qualquer site por aí, enviaria um **recadastramento** do tal cartão por *e-mail*? E para você baixar um programa?
- O indicador principal da balela e último recurso para identificar possíveis pragas: **o link**. Note que o *link* não aponta para um domínio de Internet com o nome do Bradesco (que seria *http&#58;//bradesco.com.br*). Além disso, eles apontam para sites diferentes, um do outro, um deles com extensão .de que significa estar hospedado na Alemanha (!). Ambos apontam para uma pasta de imagens (*/images/www*) o que, de cara, nos dá indicativos fortes de que se trata de uma cilada.

Então, **fique atento** e não clique, não baixe, não preencha nada que você não tenha absoluta certeza do que se trata na *Internet*, e, na dúvida, **ligue para o seu banco** ou o remetente da mensagem e se certifique do que foi enviado.

### Mensagem original – versão 1 (screenshot)

<p><img loading="lazy" decoding="async" class="size-full wp-image-279 alignnone" title="Seu Cartão Chave de Segurança Expirou" src="http://balela.info/wp-content/uploads/2009/12/balela-bradesco-cartao-chave.png" alt="Seu Cartão Chave de Segurança Expirou" width="589" height="303" /></p>

### Mensagem original – versão 2 (screnshot)

<p><img loading="lazy" decoding="async" class="alignnone size-full wp-image-280" title="Seu Cartão Chave de Segurança Expirou 2" src="http://balela.info/wp-content/uploads/2009/12/balela-bradesco-cartao-chave-2.png" alt="Seu Cartão Chave de Segurança Expirou 2" width="589" height="305" /></p>

### Mensagem original – versão 2 (texto)

> From: Banco Bradesco S.A\
> To: furkin&#64;furkin.com.br\
> Sent: Monday, December 07, 2009 5:25 PM\
> Subject: Seu Cartão Chave de Segurança Expirou
>
> Seu Cartão Chave de Segurança Expirou
>
> O Bradesco Internet Banking é a maneira mais segura, rápida e fácil para obter todas as informações sobre a sua conta. Sem contar que você tem o acesso na ponta dos dedos, na hora em que você desejar.
>
> Com toda essa comodidade, para deixar você ainda mais seguro, o Bradesco, solicita o recadastramento de seu Cartão Chave de Segurança para continuar acessando sua conta normalmente e desfrutando de todas as comodidades de dentro de sua própria casa.
>
> Recadastre Seu Cartão Chave de Segurança aqui \[*link malicioso 1 removido*\]
>
> Devido ao grande número de acessos simultâneos o site pode vir a apresentar problemas técnicos, caso ocorra utilize-se da opção abaixo:
>
> Recadastre Seu Cartão Chave de Segurança aqui \[*link malicioso 2 removido*\]
>
> Informamos que caso o recadastramento não seja efetuado, sua conta será bloqueada por motivos de segurança, o desbloqueio poderá ser solicitado atravês de sua agência de relacionamento.
>
> De qualquer forma, fica a dica: Informações on-line, seguras e sem nenhuma burocracia, basta acessar www&#46;bradesco.com.br.
>
> <p><cite>Mensagem recebida via e-mail em 07/12/2009 por nossa leitora <a title="tipogravura" href="http://tipogravura.com" target="_blank">Vânia Brito</a>.</cite></p>
