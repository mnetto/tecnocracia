---
title: "Como pagar boleto vencido pela Internet?"
slug: "como-pagar-boleto-vencido-pela-internet"
date: 2010-02-25T12:13:16-03:00
lastmod: 2025-11-03T16:11:10-03:00
description: "Com o reBoleto você acessa numa só página os links oficiais para gerar segunda via de boleto vencido via Internet. Atualize boleto no site oficial"
categories: ["produtos"]
tags: ["Atraso", "Bloqueto", "Boleto", "Finanças", "Internet Banking", "Pagamento", "reBoleto", "Vencimento", "WebApp"]
wpId: 806
comments: false
---

<h2 class="wp-block-heading has-text-align-center has-background" style="background-color:#8dbed35c">ATUALIZAÇÃO EM ABRIL / 2023</h2>

<p class="has-background has-medium-font-size wp-block-paragraph" style="background-color:#8dbed35c"></p>

<p class="has-background has-medium-font-size wp-block-paragraph" style="background-color:#8dbed35c">O cálculo para atualizar a data de pagamento de um <strong>boleto vencido</strong> não funciona mais, porque boletos sem registro não são mais emitidos há alguns anos. Dessa forma, não é mais possível utilizar nenhum sistema similar ao falecido reBoleto para revalidar um boleto vencido. A única forma de atualizar um boleto vencido é solicitar uma <strong>segunda via ao emissor</strong> ou ao banco do emissor.</p>

<div class="wp-block-image">
<figure class="alignright size-full is-resized"><a href="https://amzn.to/4nzErE4" target="_blank" rel=" noreferrer noopener"><img loading="lazy" decoding="async" width="362" height="522" src="/wp-content/uploads/2010/02/image.png" alt="Guia definitivo para você sair da dívidas e economizar" class="wp-image-17621" style="width:271px;height:auto" title="Guia definitivo para você sair da dívidas e economizar" srcset="/wp-content/uploads/2010/02/image.png 362w, /wp-content/uploads/2010/02/image-208x300.png 208w" sizes="auto, (max-width: 362px) 100vw, 362px" /></a></figure>
</div>

**ATUALIZAÇÃO EM 2020:** Fui forçado a remover o reBoleto definitivamente por uma série de tentativas dos próprios bancos, através de seus advogados, alegando uso indevido de marca. Desisti. Busquem no Google como gerar a segunda via dos boletos.

**ATUALIZAÇÃO EM 2013:** O **reBoleto está de volta** 🙂 Viva o reBoleto \\o/

**ATUALIZAÇÃO EM 2012:** O **serviço de geração de nova linha digitável para boletos vencidos** teve que ser retirado do ar, por exigência da <a href="http://www.abbc.org.br" target="_blank" rel="noreferrer noopener nofollow">Associação Brasileira de Bancos</a>, ABBC.

Recebi uma <a href="/wp-content/uploads/2010/02/Notificacao_ABBC_reBoleto.pdf" target="_blank" rel="noreferrer noopener nofollow">notificação extrajudicial</a> pedindo a retirada do site, sob a alegação de estar facilitando a fraude em títulos, a confusão de não identificação de pagamentos por parte dos credores e incentivando processos de clientes contra empresas e bancos. Apesar de discordar das alegações e mesmo tendo argumentado em reunião convocada por mim na ABBC que o reBoleto é tão somente uma ferramenta utilizada para o cálculo, com o mesmo poder que uma calculadora ou papel e caneta, e não ter surtido efeito algum, decidi não entrar em nenhuma briga judicial e estou acatando a notificação.

Agradeço a todo o apoio que tenho recebido, elogios e até ofertas de escritórios de advocacia para defender o reBoleto. Muito obrigado mesmo. A decisão está tomada.

Para todos vocês que me conhecem e ao meu trabalho, em breve terei novidades sobre esse site. A funcionalidade de regerar boletos já era, mas o reBoleto está longe de estar morto ;-).

**VIVA O REBOLETO!**

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<h3 class="wp-block-heading has-text-align-center has-background" style="background-color:#8dbed35c"><strong>POST ORIGINAL (Referência histórica apenas: NÃO VALE MAIS!)</strong></h3>

Há algum tempo, em meados do ano passado mais precisamente, descobri em uns fóruns na rede qual a técnica utilizada para **“revalidar” um boleto vencido** e, dessa forma, evitar enormes filas de bancos só para calcular multa e juros. Matemática básica eu sei fazer tranquilamente em casa, por que diabos deveria enfrentar filas? Foi quando criei uma versão pessoal, em JavaScript e feita de qualquer jeito, de uma futura webapp – que por falta de tempo só foi sair agora.

## reBoleto : Pague boletos vencidos pela Internet

<div class="wp-block-image">
<figure class="aligncenter"><a href="http://manoelnetto.com/reboleto"><img loading="lazy" decoding="async" width="600" height="376" src="/wp-content/uploads/2010/02/reboleto-screenshot.gif" alt="" class="wp-image-807" title="reboleto-screenshot"/></a></figure>
</div>

O **reBoleto** é uma mini-webapp que foi feita em umas horinhas de folga para não deixar o cérebro viciado. Programar estimula os neurônios, fica a dica. A ideia e a execução são super simples. O usuário que **perdeu o prazo de pagamento de um boleto** e não tem tempo ou paciência (ou ambos) para pegar filas intermináveis somente para calcular multa e juros por conta de 2 diazinhos de atraso, não precisa mais ranger os dentes. Baste acessar a página do **reBoleto** e preencher os dados para calcular automaticamente o valor que você deve pagar a mais. E não é só “ilson”, o **reBoleto** também vai exibir a linha digitável com o novo valor e a data de vencimento atualizada, permitindo a você pagar sua dívida **sem enfrentar filas**. Não é lindo?

## Como utilizar o reBoleto

Ao acessar a página do webapp, você vai encontrar alguns poucos campos a serem preenchidos, tudo muito fácil e auto-explicativo.

1\. Na primeira parte, você deve digitar o número do seu boleto, a parte numérica chamada “linha digitável”, formada por 8 sequências separadas por espaços ou pontos.

**NOTA**: os boletos de serviços como luz, água, telefone, não se encaixam nessa categoria, pois são modelos de convênio e podem ser pagos mesmo após o vencimento.

2\. No campo “novo vencimento”, você deve preencher a data em que irá pagar o boleto, expressa em dia / mês / ano. Por padrão, essa data vem preenchida com o dia de hoje (hora do servidor, então pode haver diferença dependendo do horário).

3\. Os campos seguintes são relativos í&nbsp;s taxas pagas pelo atraso no pagamento. Normalmente, no documento existe a discriminação de um valor para a multa, que é fixo e um valor de juros, expresso em valor diário ou mensal. Para o reBoleto eu adotei o cálculo por dia, então, se o valor no seu boleto vier expresso por mês, divida-o por 30 e preenche o campo.

**NOTA**: para facilitar o cálculo, eu coloquei tanto o valor multa quanto juros em Reais (R$), então, se o seu boleto contiver valores expressos em percentagem, você deve fazer o cálculo antes de preencher os campos. Qualquer calculadora de 1 real ou a do seu sistema operacional (Windows, Linux, MacOS) possui cálculo de percentagem, então, fica muito fácil.

Após preencher os campos, basta clicar em “recalcular boleto” para saber o valor a ser pago e a linha digitável válida.

## Observações importantes

1\. Boletos de convênios <span style="text-decoration: underline;">não precisam utilizar esse mecanismo</span>, eles normalmente podem ser pagos após a data de vencimento, e os valores devidos por atraso são adicionados na próxima fatura. É o caso das empresas de energia elétrica, telefonia, tv a cabo, água e gás.

2\. Boletos de <span style="text-decoration: underline;">cartão de crédito</span> também entram no quesito acima, embora o formato seja o mesmo do que abordamos no **reBoleto**. Por se tratar de fatura de crédito, as taxas por atraso são acrescentadas na fatura seguinte, junto com as taxas de crédito rotativo (fuja disso).

3\. Alguns boletos onde há a instrução de que só podem ser pagos em agências bancárias, não funcionarão com esse sistema. O **reBoleto** gera a nova linha digitável, mas você não conseguirá pagá-lo via Internet. Isso é uma restrição do emissor do boleto e do banco, portanto, não há o que fazer. A sugestão é ir até um caixa eletrônico e pagar por lá, para evitar as filas das agências.

4\. Ainda existem contratos de boletos pré-impressos aos montes. Nesses modelos, geralmente o emissor preenche valor e data de vencimento manualmente ou em máquinas de escrever. Não aconselho a utilização do **reBoleto** com esses documentos, pois geralmente a empresa emissora controla o pagamento pelo valor (usam geralmente os centavos do pagamento para identificar o cliente), ao invés do “nosso número”, utilizado na maioria das vezes.

## Acesse, teste e deixe suas impressões aqui

Gostaria muito de saber das opiniões de vocês sobre o **reBoleto**. Tem alguma dica? Dúvida, talvez? Uma ideia de implementação? Vou adorar ouvir vocês e saber dos seus testes. Se puderem divulgar, também agradeço de monte.

**reBoleto : Pague boletos vencidos pela Internet** 🙂

**NOTA** (última, prometo): Não, o nome do app não tem nenhuma relação com uma certa dancinha que explodiu no carnaval da Bahia esse ano. Eu pensei nesse nome desde que fiz a primeira versão, antes de ouvir falar em “rebolation” ;-).
