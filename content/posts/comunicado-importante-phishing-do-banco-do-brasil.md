---
title: "Comunicado importante! – Phishing do Banco do Brasil"
slug: "comunicado-importante-phishing-do-banco-do-brasil"
date: 2008-03-01T18:13:57-03:00
lastmod: 2023-04-07T19:17:17-03:00
description: "Phishing Scam com site de apoio, simulando tela de login do Banco do Brasil, engana usuários correntistas para roubar-lhes a senha de acesso, com o pretexto de recadastramento de sessão expirada. Muito cuidado e atenção ao lidar com esse tipo de golpe."
categories: ["sec"]
tags: ["Banco do Brasil", "BB", "Cadastro", "Phishing", "Roubo", "Senha"]
wpId: 1485
comments: false
---

<div class="wp-block-image">
<figure class="alignright size-full is-resized"><a href="https://amzn.to/3UqxlVO" target="_blank" rel="noreferrer noopener"><img loading="lazy" decoding="async" src="/wp-content/uploads/2023/04/image-17.png" alt="" class="wp-image-17487" width="238" height="329" srcset="/wp-content/uploads/2023/04/image-17.png 578w, /wp-content/uploads/2023/04/image-17-217x300.png 217w" sizes="auto, (max-width: 238px) 100vw, 238px" /></a><figcaption class="wp-element-caption">Questões gabaritadas para concurseiros</figcaption></figure>
</div>

A mensagem abaixo parece bem simples e bastante “amadora” por assim dizer, mas muita gente pode cair no golpe, seja por displicência, ingenuidade ou confiança na marca BB. O grande diferencial dessa mensagem é que existe um site falso por trás, imitando a tela de login do BB muito bem e com isso enganando os usuários para roubar-lhes as senhas.

Vamos às dicas para identificar as balelas simples ou não e não cair nelas, por mais inofensivas que pareçam ser.

1. Em primeiro lugar, é preciso estar atento para os serviços que você utiliza. Se você é cliente do BB, sabe que a “Caixa Postal Privativa e Segura” não é um serviço de e-mails, mas uma seção do serviço Internet Banking da empresa. Se você nem é cliente do BB, a resposta já está dada, correto?
2. Expiração de acesso do usuário por conta de atualização dos servidores? Isso não existe e declarar isso seria um tiro no pé da própria empresa. Nenhum usuário pode ser penalizado por algo feito pela empresa, com o pretexto que for. E mesmo assim, se um simples desbloqueio de cartão / senha tem que ser feito nos terminais de auto-atendimento, você acha que um link de Internet resolveria um problema como esse?
3. E por falar em link, note que o texto informa um endereço dentro do site do BB, mas o link verdadeiro (passe o mouse por cima, sem clicar, e olhe o rodapé) link aponta para *198.170.100.170/aapf/login.jspaapf.IDH=sim.php*, um endereço IP qualquer, sem *HTTPS* (ou seja, um endereço inseguro), contendo um emaranhado de letras que confundem o leitor e o fazem acessar um **site falso**.
4. Aí é que mora o perigo. O site falso exibido no endereço acima é uma cópia muito bem feita da página de login do Banco do Brasil, que imita inclusive a validação de conta e agência. Claro que algumas pequenas diferenças fazem o observador não cair nessa:
   - Se você usa o Firefox, será avisado imediatamente de que se trata de um site falso e que pode prejudicar o seu computador.
   - O “gênio” que criou a página copiou até a imagem que diz: “**Atenção. O BB não está cadastrando computadores de clientes de forma automática**” seguindo com “**O BB não envia e-mails aos seus clientes**“.
   - Os botões de contraste, que clareiam ou escurecem os números da senha, não funcionam.
   - A senha pode ser digitada diretamente no campo texto, coisa que o sistema do BB, feito em JAVA, não permite.

**ATENÇÃO!** Se você foi vítima desse golpe, ligue **imediatamente** para o atendimento do Banco do Brasil (*4004-0001 nas capitais e 0800-729-0001 em todo o Brasil*), informe o que ocorreu e solicite mudança de suas senhas.

## Mensagem original (texto)

> <div class="wp-block-image">
> <figure class="alignright size-full is-resized"><a href="https://amzn.to/3nJgXmR" target="_blank" rel="noreferrer noopener"><img loading="lazy" decoding="async" src="/wp-content/uploads/2023/04/golpe-na-internet.jpeg" alt="" class="wp-image-17335" width="254" height="360" srcset="/wp-content/uploads/2023/04/golpe-na-internet.jpeg 353w, /wp-content/uploads/2023/04/golpe-na-internet-212x300.jpeg 212w" sizes="auto, (max-width: 254px) 100vw, 254px" /></a><figcaption class="wp-element-caption"><a href="https://amzn.to/3nJgXmR" target="_blank" rel="noreferrer noopener">Livro disponível na Amazon</a>, super barato, ajuda pessoas a não cair em golpes online.</figcaption></figure>
> </div>
>
> Assunto: Comunicado importante!\
> Data: Sat, 01 Mar 2008 00:09:39 -0300\
> De: Departamento de Cadastro e Segurança Banco do Brasil SA &lt;recadastro&#64;bb.com.br>
>
> Caro cliente,
>
> Seu acesso ao BB Internet Banking foi expirado pelo sistema, devido a atualização de nossos Servidores. Informamos que para continuar o acesso será necessário acessar o endereço abaixo e validar seu cadastro:
>
> http&#58;//www&#46;bb.com.br/portalbb/home/geral/index.bb
>
> Ou entre em contato conosco pelos telefones:\
> Capitais e suas regiões metropolitanas e cidades: 4002-6300\
> Demais localidades: 0800-729 0001
>
> Agradecemos a cooperação.
>
> <p class="wp-block-paragraph"><cite>Mensagem recebida por e-mail em 01/03/2008</cite></p>
