---
title: "Phorm desembarca no Brasil, trazida pela Oi"
slug: "phorm-desembarca-no-brasil-trazida-pela-oi"
date: 2010-06-07T00:32:00-03:00
lastmod: 2013-11-26T20:56:36-03:00
description: "O meu amigo Knutz avisou lá no CyberVida sobre a vinda do Phorm para o Brasil. A solução, que já foi banida na Europa, enfrenta um sério movimento de…"
categories: ["internet", "sec"]
tags: ["Bloqueio", "Oi", "Phorm", "Proteção", "Publicidade", "Rastreio", "segurança", "Spyware", "Velox", "Vigilantismo", "Webwise"]
wpId: 876
comments: false
---

<p><img loading="lazy" decoding="async" class="alignright size-full wp-image-879" title="computer-privacy" src="/wp-content/uploads/2010/06/computer-privacy.jpg" alt="" width="290" height="309" srcset="/wp-content/uploads/2010/06/computer-privacy.jpg 290w, /wp-content/uploads/2010/06/computer-privacy-281x300.jpg 281w" sizes="auto, (max-width: 290px) 100vw, 290px" />O meu amigo <strong>Knutz</strong> <a title="A Oi Velox e a ameaça í  sua privacidade : CyberVida" href="http://cybervida.com.br/a-oi-velox-e-a-ameaca-a-sua-privacidade" target="_blank">avisou lá no CyberVida</a> sobre a vinda do <strong>Phorm</strong> para o Brasil. A solução, que já foi banida na Europa, enfrenta um sério movimento de resistência na Internet, inclusive com grandes nomes se juntando ao protesto. A Phorm fornece uma forma de rastrear os passos do usuário na Internet e (teoricamente) utilizá-los para fornecer publicidade direcionada.</p>

Uma solução controversa similar [já é utilizada pela Google em seu AdWords/AdSense desde o ano passado](/o-google-sabe-quem-e-voce-tinha-alguma-duvida/ "O Google sabe quem é você : Tecnocracia"), sem muito alarde. Nesse caso, o usuário só consegue ser rastreado em sites em que a solução de publicidade da Google é utilizado e, também teoricamente, só serve para montar um “perfil de consumo” de publicidade segmentada.

Segundo a [matéria divulgada na Revista Época](http://revistaepoca.globo.com/Revista/Epoca/0,,ERT145587-15224-145587-3934,00.html "Um espião em seu computador : Revista Época"), o programa **BT Webwise** da Phorm entra no país com o nome de “**Navegador**” e vem trazido pela operadora **Oi Velox**. O programa já está sendo testado com clientes de banda larga do Rio de Janeiro da operadora e promete ser a próxima dor de cabeça da privacidade. Instalado e ativo no provedor, é possível rastrear toda e qualquer ação que o usuário faz via Internet, além de poder monitorar o conteúdo dessa navegação (exceto, claro, nos sites seguros, com criptografia).

A empresa afirma que o serviço será “opt-in” (o usuário escolhe quando participar), mas na **British Telecom**, na Inglaterra, país de origem da empresa, o problema começou justamente porque isso não aconteceu. Todos os clientes usavam, sem saber, o tal programa e só pedindo pra sair é que eram (supostamente) removidos do programa. Você confia numa empresa que já fez isso antes? Acredita que aqui será diferente, ou mesmo que eles realmente deixarão de rastreá-lo caso você peça? Se você é security freak como eu, certamente prefere não arriscar.

## Como funciona o BT Webwise da Phorm

Montei o infográfico abaixo para ilustrar o funcionamento do programa da Phorm. Basicamente ele **intercepta todas as chamadas** e executa redirecionamentos (de 2 a 4 por requisição), para gerar o banco de dados com o perfil de navegação do usuário. Confira na imagem abaixo.

<p><img loading="lazy" decoding="async" class="aligncenter size-full wp-image-878" title="Funcionamento do BT Webwise da Phorm : infográfico por Manoel Netto" src="/wp-content/uploads/2010/06/infografico-bt-webwise-tecnocracia.png" alt="" width="650" height="400" srcset="/wp-content/uploads/2010/06/infografico-bt-webwise-tecnocracia.png 650w, /wp-content/uploads/2010/06/infografico-bt-webwise-tecnocracia-300x184.png 300w" sizes="auto, (max-width: 650px) 100vw, 650px" /></p>

## Como bloquear o Phorm e sua invasão de privacidade

Assim como existem [plugins para barrar o rastreamento da Google](http://www.google.com/ads/preferences/plugin/ "Plugin de bloqueio do rastreamento do AdSense"), também já foi criada uma [extensão do Firefox que impede que a Phorm rastreie seus passos na Internet](https://www.dephormation.org.uk/?page=3 "Plugin de bloqueio da Phorm para Firefox"). A diferença é que no primeiro caso, foi a própria Google que disponibilizou o plugin.

Se você usa Firefox, baixe e instale a [extensão Dephormation](https://www.dephormation.org.uk/?page=3 "Dephormation extension for Firefox") e navegue tranquilo a partir de hoje.

Caso você possua um site ou blog, também pode barrar a ação da Phorm para seus usuários, assim como já afirmaram ter feito **Jeff Bezos**, da Amazon e **Jimmy Wales**, da Wikipedia. Para isso, basta adicionar ao cabeçalho de seu site, em todas as páginas, o seguinte código:

<p><code>&lt;?php<strong><span style="color: #0000cc;"><br />
setcookie("webwise-uid", "Dephormation Test Cookie");<br />
require_once("tripwire.php");</span></strong><br />
?&gt;<br />
&lt;html&gt;<br />
&lt;head&gt;<br />
<strong><span style="color: #0000cc;"> &lt;script language="javascript" src="tripwire.js"&gt;&lt;/script&gt;</span></strong><br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
... bla bla blá, aqui vai todo o código de sua página ...<br />
&lt;/body&gt;<br />
&lt;/html&gt;<br />
</code></p>

[Baixe os arquivos tripwire.php e tripwire.js](http://www.dephormation.org.uk/server/cookie_tripwire/cookie_tripwire.zip "Cookie Tripwire : Anti-Phorm") diretamente do site dos autores. O código acima altera o cookie utilizado pelo sistema da Phorm para rastrear os usuários, fazendo com que seja mais difícil fazê-lo após passar por seu site.

Infelizmente, no site citado acima, já existe a sugestão de barrar o Brasil todo em suas listas de bloqueio, para sites internacionais. Como vocês podem notar, algumas ações são tão absurdas, tão ofensivas que estimulam reações violentas de quem não as aceita. Não divulguei as opções de bloqueio aqui, pois não aceito penalizar o usuário pelas escolhas terríveis de seus provedores. Temos sim, que divulgar toda e qualquer iniciativa de **vigilantismo na Internet**, mesmo que disfarçadas sob o manto da inofensiva publicidade direcionada.
