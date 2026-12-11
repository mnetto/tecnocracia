---
title: "Como usar um HD com NTFS em um MacOS"
slug: "como-usar-um-hd-com-ntfs-em-um-macos"
date: 2009-03-14T21:55:20-03:00
lastmod: 2012-05-06T13:47:12-03:00
description: "Eu tenho um HD IDE de 200 GB encostado desde que me livrei de meu último computador desktop. Era um PC rodando bem um Windows XP . Por falta de tempo…"
categories: ["produtos"]
tags: ["Firewire", "HD", "How-To", "MacFUSE", "MacOS", "NTFS", "read-only", "read-write"]
wpId: 587
comments: false
---

Eu tenho um **HD IDE de 200 GB** encostado desde que me livrei de meu último computador desktop. Era um PC rodando bem um **Windows XP**. Por falta de tempo, preguiça, vergonha na cara e (o principal motivo) nunca ter precisado de nenhum arquivo que estava no backup, não havia ainda comprado um [case externo para ligar o HD](http://www.submarino.com.br/produto/10/21310599/case+p/+hd+de+3,5+externo+usb+2.0+-+goldship?franq=172921 "Case externo de HD USB") no notebook.

Como ganhei um do [Komel](http://brasigo.com.br/usuario/gkomel "Brasigo : Perfil de Komel") (valeu, Mafa!), resolvi ligar e testar se ele ainda estava funcionando, depois de tanto tempo guardado (muito bem guardado, com plástico bolha e tudo). **Meu primeiro teste foi ligá-lo no MacBook**, pois o único cabo disponível era [Firewire](http://www.submarino.com.br/produto/10/292365/cabo+firewire+6+x+4+de+1,8mts?franq=172921 "Cabo Firewire no Submarino") e os PCs aqui de casa não possuem essa interface. Liguei, funcionou, belezinha! It’s alive! 🙂

A primeira coisa que tentei fazer foi renomear o HD, opção que não estava disponível. Imagem abaixo do Disk Utility.

<p class="aligncenter"><img loading="lazy" decoding="async" class="aligncenter" title="Disk Utility mostrando que o disco não era writable" src="" alt="" width="500" height="414" /></p>

Ao investigar, descobri que o danado estava em modo read-only e comecei a minha caça no Google **pelo problema** encontrado (query: *mac os firewire ntfs read-only*). Os primeiros resultados, sites de suporte ao Mac e etc, davam conta de que o Mac não conseguia escrever no NTFS (sistema nativo do XP, além do NT) e que a única maneira seria simplesmente plugar num Windows, fazer um backup, formatar o HD como FAT32 (eca) e daí o equipamento estava pronto para ser lido tanto em um Mac quanto em um PC.

Ah tá, eu não aceito as primeiras sugestões que me dão, portanto, mudei minha query de busca **para a solução** que eu queria (query: *mac os ntfs read-write*). **BINGO**!

### Como usar um HD NTFS tanto no Windows quanto no MAC OS

1\. Baixe e instale o [MacFUSE](http://code.google.com/p/macfuse/ "MacFUSE")

<p style="text-align: center;"><img loading="lazy" decoding="async" class="aligncenter" title="MacFUSE tela de instalação" src="" alt="" width="500" height="356" /></p>

2\. Baixe e instale o módulo [NTFS do MacFUSE](http://macntfs-3g.blogspot.com/ "MacFUSE NTFS / 3G")

<p style="text-align: center;"><img loading="lazy" decoding="async" class="aligncenter" title="Módulo NTFS do MacFUSE" src="" alt="" width="500" height="356" /></p>

3\. Reinicie o Mac (queria usar uma solução Windows sem reiniciar?)

4\. Plugue e use o seu HD NTFS normalmente

<p style="text-align: center;"><img loading="lazy" decoding="async" class="aligncenter" title="Disk Utility details" src="" alt="" width="500" height="466" /></p>

**Qual a lição aprendida, turma?**

### Ao fazer uma busca, nunca foque no problema, mas na solução!

**DISCLAIMER**: use a solução acima por sua conta e risco. Comigo funcionou, mas não quer dizer que vá funcionar com você necessariamente. It’s up to you, guy!

*Thanks to [Leon Ho’s how-to @ LifeHack](http://www.lifehack.org/articles/lifehack/how-to-read-and-write-ntfs-windows-partition-on-mac-os-x.html "How-to read and write NTFS partitions on MacOS")*
