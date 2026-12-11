---
title: "TwitterTrain. It’s a trap!"
slug: "twittertrain-its-a-trap"
date: 2009-06-15T22:32:15-03:00
lastmod: 2013-11-26T21:12:31-03:00
description: "TwitterTrain é um site que utiliza um esquema de pirâmide para prometer inflar artificialmente o número de seguidores de um usuário no Twitter, mas usa spam para se auto-divulgar, sem sua permissão."
categories: ["internet", "sec"]
tags: ["armadilha", "Balela", "golpe", "Trap", "Twitter", "TwitterTrain"]
wpId: 657
comments: false
---

<p style="text-align: center;"><img loading="lazy" decoding="async" class="size-full wp-image-658 aligncenter" title="Twitter TRAP" src="/wp-content/uploads/2009/06/Picture-2.png" alt="Twitter TRAP" width="590" height="123" srcset="/wp-content/uploads/2009/06/Picture-2.png 590w, /wp-content/uploads/2009/06/Picture-2-300x63.png 300w" sizes="auto, (max-width: 590px) 100vw, 590px" /></p>

<p style="text-align: center;"><em>IT&#8217;S A TRAP!</em></p>

Ontem eu acessei um site indicado no Twitter que prometia “aumentar seu número de seguidores”. Fui conferir e de cara desconfiei, pois o site pedia que eu logasse no Twitter – pelo menos era usando o OAuth, que funciona como um OpenID, em que eu não preciso fornecer minha senha dentro do site externo.

Ao logar no OAuth e ser redirecionado para a página seguinte, descobri do que se tratava. Um esqueminha bem porco, de pirâmide, que te obriga a seguir todo mundo que está listado na primeira página e após isso faz com que seu usuário esteja presente como um dos listados (se é que faz mesmo, pode ser tudo parte do golpe). Como todo esquema de pirâmide, funciona para os primeiros usuários, do topo da pirâmide (HerbaLife mode on). E como método de aumentar sua base de seguidores, é tão artificial quanto <a title="Infle seu Twitter artificialmente com um script" rel="nofollow" href="http://www.infohelp.org/danilo-salles/twitter-adicione-todos-seguidores-com-um-clique/" target="_blank">o tal script polêmico</a>.

## It’s a trap!

Percebendo isso, não passei adiante, que seria seguir todo mundo e depois clicar em JOIN. Ao contrário, cliquei em LOG OUT e não voltei mais ao site. Cheguei a enviar [uma mensagem ao Twitter](http://twitter.com/mnetto/statuses/2167215204 "Twitter TRAP") avaliando o tal serviço e informando que não o utilizaria.

Hoje, vi duas respostas estranhas em minha conta e acessei tentando ver qual mensagem minha havia gerado tais respostas. Nada estranho. Desconfiado, fui para o [search do Twitter](http://search.twitter.com "Twitter Search"), que indexa tudo e não remove do índice após removermos qualquer mensagem. Descobri que os FDPs utilizaram minha conta para enviar uma mensagem de propaganda, que eu NíƒO autorizei, de um serviço que eu NíƒO aceitei fazer parte e logo após apagaram a mensagem, para não deixar rastros. Uma questão de caráter. Ou falta dele.

<p style="text-align: center;"><img loading="lazy" decoding="async" class="size-full wp-image-661 aligncenter" title="Twitter TRAP" src="/wp-content/uploads/2009/06/Picture-8.png" alt="Twitter TRAP" width="601" height="89" srcset="/wp-content/uploads/2009/06/Picture-8.png 601w, /wp-content/uploads/2009/06/Picture-8-300x44.png 300w" sizes="auto, (max-width: 601px) 100vw, 601px" /></p>

<p style="text-align: center;"><em>IT&#8217;S A TRAP!</em></p>

Muito puto, fui ao site e tentei achar a opção de remover qualquer autorização ou rastro meu do serviço. Não achei, e a única opção que dizia “stop auto-tweets” simplesmente não funciona.

<p style="text-align: center;"><img loading="lazy" decoding="async" class="size-full wp-image-659 aligncenter" title="Twitter TRAP" src="/wp-content/uploads/2009/06/Picture-3.png" alt="Twitter TRAP" width="517" height="174" srcset="/wp-content/uploads/2009/06/Picture-3.png 517w, /wp-content/uploads/2009/06/Picture-3-300x100.png 300w" sizes="auto, (max-width: 517px) 100vw, 517px" /></p>

<p style="text-align: center;"><em>IT&#8217;S A TRAP!</em></p>

## Como resolver

Felizmente há uma solução, pois se eu usei OAuth, o Twitter tinha que guardar alguma forma de “des-autorizar o desgracento piramideiro”. E há! Veja:

<p style="text-align: center;"><img loading="lazy" decoding="async" class="size-full wp-image-660 aligncenter" title="Twitter TRAP" src="/wp-content/uploads/2009/06/Picture-7.png" alt="Twitter TRAP" width="556" height="219" srcset="/wp-content/uploads/2009/06/Picture-7.png 556w, /wp-content/uploads/2009/06/Picture-7-300x118.png 300w" sizes="auto, (max-width: 556px) 100vw, 556px" /></p>

Dentro do Twitter, devidamente logado, clique no menu superior em **Settings** e depois na aba **Connections**. Encontre o site-armadilha **Twit Tr** e clique em **Revoke Access**. Depois disso,[ abra um chamado reclamando da má-fé do TwitterTrap – digo – Train](http://twitter.zendesk.com/requests "Chamado no Twitter"), para evitar que esses trapaceiros continuem fazendo o que fazem.

### **Lição aprendida**: ao testar qualquer coisa nova, use uma conta fake.
