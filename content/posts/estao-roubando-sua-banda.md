---
title: "Estão roubando sua banda?"
slug: "estao-roubando-sua-banda"
date: 2007-03-23T08:52:08-03:00
lastmod: 2007-04-30T12:32:02-03:00
description: "Ontem na blogosfera ocorreu uma discussão apaixonada sobre plágio de textos na Internet, normalmente ocorrendo por parte de blogueiros que não possuem…"
categories: ["internet"]
tags: []
wpId: 67
comments: false
---

Ontem na blogosfera ocorreu uma discussão apaixonada sobre plágio de textos na Internet, normalmente ocorrendo por parte de blogueiros que não possuem Q.I. suficiente para criar um texto e acabam copiando-o na íntegra e colando em seu próprio blog, sem referenciar a fonte. Aliás, essa última parte da frase é justamente o que caracteriza o plágio.

Sem querer entrar nesse mérito agora, percebemos que além de copiar os textos, o plagiador também estava roubando a banda de hospedagem dos blogs plagiados, pois ao copiar e colar somente, ele estaria utilizando a imagem original que continuava hospedada no servidor do blog copiado, apenas referenciando-a, técnica conhecida como hotlink.

Vi no [A List Apart](http://alistapart.com "A List Apart") um [artigo muito interessante](http://alistapart.com/articles/hotlinking "A List Apart : Hotlinking") sobre isso e resolvi publicar a dica aqui, pois servirá para muitos que tem essa preocupação (recomendo a leitura do artigo original, muito mais detalhado e completo). A técnica é um pouco diferente da utilizada pelo Cardoso ([que substitui a imagem original por uma outra](http://www.carloscardoso.com/?p=283 "Cardoso : Ladrão de banda eu passo fogo")), pois mesma na substituição, apesar da grande satisfação em sacanear o plagiador, não resolve o problema pois continua consumindo a banda.\
\
**Primeiro : Crie um arquivo que exibirá sua imagem original**

Copio aqui (com alguma alteração) o arquivo sugerido no artigo do Thomas Scott, feito em PHP. Salve-o com um nome sugestivo, como *showpic.php*.

<ol class="code">
<li>&lt;?php</li>
<li>header(&#8220;Content-type: text/html&#8221;);</li>
<li>header(&#8220;Expires: Mon, 26 Jul 1997 05:00:00 GMT&#8221;);</li>
<li>header(&#8220;Cache-Control: no-store, no-cache, must-revalidate&#8221;);</li>
<li>header(&#8220;Cache-Control: post-check=0, pre-check=0&#8221;, false);</li>
<li>header(&#8220;Pragma: no-cache&#8221;);</li>
<li>$pic = strip_tags( $_GET[&#8216;pic&#8217;] );</li>
<li>if ( ! $pic ) { die(&#8220;Nenhuma imagem foi especificada.&#8221;); }</li>
<li>?&gt;</li>
<li>&lt;!DOCTYPE HTML PUBLIC &#8220;-//W3C//DTD HTML 4.01//EN&#8221; &#8220;http://www.w3.org/TR/html4/strict.dtd&#8221;&gt;</li>
<li>&lt;html&gt;</li>
<li>&lt;head&gt;</li>
<li>&lt;title&gt;&lt;?php echo($pic); ?&gt;&lt;/title&gt;</li>
<li>&lt;meta http-equiv=&#8221;Content-Type&#8221; content=&#8221;text/html; charset=iso-8859-1&#8243;&gt;</li>
<li>&lt;/head&gt;</li>
<li>&lt;body&gt;</li>
<li>&lt;div align=&#8221;center&#8221;&gt;</li>
<li>    &lt;p&gt;Imagem retirada de : &lt;a href=&#8221;http://www.seublog.com/&#8221;&gt; SeuBlog.com &lt;/a&gt;.&lt;/p&gt;</li>
<li>    &lt;p&gt;&lt;img src=&#8221;/&lt;?php echo($pic); ?&gt;&#8221; alt=&#8221;Imagem retirada do  Seublog.com&#8221;&gt;&lt;/p&gt;</li>
<li>&lt;/div&gt;</li>
<li>&lt;/body&gt;</li>
<li>&lt;/html&gt;</li>
</ol>

**Segundo : Altere ou crie o .htaccess do seu blog**

Ok, infelizmente essa técnica só terá serventia se você tem acesso ao diretório raiz do seu blog / site. Sites hospedados no blogspot.com por exemplo, não poderão se aproveitar disso. Recomendo uma [hospedagem](/hospedagem "DreamHost.com: Use o promocode TECNOCRACIA e ganhe descontos") decente. Se você não sabe o que é um arquivo .htaccess, veja [aqui antes](http://httpd.apache.org/docs/1.3/howto/htaccess.html "Apache.org : Tutorial do .htaccess [en]") (em inglês).

<ol class="code">
<li>RewriteEngine On</li>
<li>RewriteCond %{REQUEST_FILENAME} .*jpg$|.*gif$|.*png$ [NC]</li>
<li>RewriteCond %{HTTP_REFERER} !^$</li>
<li>RewriteCond %{HTTP_REFERER} !seublog\.com [NC]</li>
<li>RewriteCond %{HTTP_REFERER} !umoutrositeseu\.com [NC]</li>
<li>RewriteCond %{HTTP_REFERER} !google\. [NC]</li>
<li>RewriteCond %{HTTP_REFERER} !search\?q=cache [NC]</li>
<li>RewriteRule (.*) /showpic.php?pic=$1</li>
</ol>

Essa regrinha, usa o mod_rewrite do Apache para reescrever a requisição í&nbsp; imagem (linha 2) e impedir qualquer site de fazer hotlink (com exceção dos sites listados nas linhas 4 a 7). Se o site inserir sua imagem na página, receberá uma imagem quebrada, se o site fizer um link direto, será redirecionado para uma página sua (showpic.php) que exibirá a imagem e os créditos que você definir.

**UPDATE IMPORTANTE**: Se você usa WordPress ou outro CMS que já utiliza o .htaccess para criar *permalinks* e fazer segurança, cuidado para não sobrepor o arquivo. Baixe-o, edite-o e adicione as linhas acima. No caso do WordPress, não precisa adicionar a linha 1. Insira as linhas 2 a 8 após o “RewriteRule . /index.php \[L\]” e antes do “&lt;/IfModule>”.

Gostou da solução? Espalhe a palavra!
