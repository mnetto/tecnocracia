---
title: "Como instalar o Token e Certificado Digital e-CNPJ no Mac"
slug: "como-instalar-o-token-e-certificado-digital-e-cnpj-no-mac"
date: 2012-06-22T18:38:46-03:00
lastmod: 2023-04-05T19:29:47-03:00
description: "Guia passo a passo de instalação do Token e Certificado Digital e-CNPJ no Mac OS X. Você precisa de duas coisas, basicamente: fazer o Mac reconhecer o token físico e fazer o seu Firefox reconhecer o Certificado Digital utilizado."
categories: ["util"]
tags: ["Certificado Digital", "Drivers", "e-CNPJ", "Mac", "MacOS", "SafeNet", "segurança", "Token", "tutorial"]
wpId: 1136
comments: false
---

<div class="wp-block-image">
<figure class="alignright"><img loading="lazy" decoding="async" width="300" height="200" src="/wp-content/uploads/2012/06/SafeNet-on-MacOS.jpg" alt="SafeNet-on-MacOS" class="wp-image-1144" title="SafeNet-on-MacOS"/></figure>
</div>

Essa é uma daquelas coisas que a gente sempre vai empurrando com a barriga até o dia em que realmente precisa. Quando tive que implementar o Certificado Digital em minha empresa, foi na correria. Tinha que emitir a NF-e Paulista naquele dia e descobri da necessidade do token, do prazo para cadastro, etc. Resultado: alguns dias de atraso no pagamento e muita correria para emitir a nota.

Como não havia um tutorialzinho básico na Internet e, por telefone, o suporte técnico dos Correios falou que só dava suporte para Windows, acabei instalando tudo no computador da empresa que estava prestando serviços e pronto. Não toquei mais no assunto, problema resolvido.

Aí hoje eu precisei emitir uma nota e … f\*deu. Segui 3 procedimentos diferentes que achei na Internet, e após 3 horas de pesquisa – incluindo uma busca louca pelos documentos que usei para criar o certificado na primeira vez – consegui instalar tudo e fazer funcionar no MacOS, sem precisar instalar uma Virtual Machine de Windows (a solução mais rápida).

## Guia passo a passo de instalação do Token e Certificado Digital e-CNPJ no Mac OS X

<div class="wp-block-image">
<figure class="alignright size-full is-resized"><a href="https://amzn.to/3KBhUqe" target="_blank" rel="noreferrer noopener"><img loading="lazy" decoding="async" src="/wp-content/uploads/2023/04/chave-de-seguranca-yubico.jpg" alt="" class="wp-image-17375" width="347" height="300" srcset="/wp-content/uploads/2023/04/chave-de-seguranca-yubico.jpg 679w, /wp-content/uploads/2023/04/chave-de-seguranca-yubico-300x259.jpg 300w" sizes="auto, (max-width: 347px) 100vw, 347px" /></a><figcaption class="wp-element-caption">Chave de segurança Yubico</figcaption></figure>
</div>

Você precisa de duas coisas, basicamente: fazer o Mac reconhecer o token físico e fazer o seu Firefox reconhecer o Certificado Digital utilizado. Aqui temos algumas restrições, pois nem todos os tokens são compatíveis com o Mac OS e você vai ter que fuçar na Internet até encontrar os benditos drivers – e pode não encontrá-los. Além disso, a Entidade Certificadora Raiz utilizada nos e-CNPJs pode não ser reconhecida por padrão em todos os navegadores e webservers.

Os passos abaixo funcionaram com a seguinte configuração:

- Token USB SafeNet iKey 4000
- Certificado Digital A3
- Empresa Certificadora: Correios

## Instalando o Token USB SafeNet iKey 4000 no Mac OS X

1. [Baixe o .zip para MacOS](http://publicacao.certificadodigital.com.br/suporte/SoftwareTokenSafenet.zip "Token Safenet para MacOS") no site do Serasa Experian
2. Descompacte-o em qualquer lugar e entre na pasta criada
3. Assegure-se que o token **NÃO** esteja conectado no seu Mac
4. Execute o arquivo instalador **SfntBorderlessPK_1.0.3.0004.mpkg** (só ele)
5. Siga as instruções na tela do instalador, aceite tudo, ok ok next next, aquele processo normal
6. Reinicie o sistema (não preciiiiisa, sabe como é, mas é recomendado)

## Instalando e validando o Certificado Digital A3 no Mac OS X

Por algum motivo bizarro, o procedimento abaixo não funciona em versões atualizadas do Firefox, então, você vai precisar baixar e instalar um Firefox antigo. Eu instalei no meu mesmo ambiente, mas você pode optar por criar um outro user no seu Mac pra rodar separado tudo. É por sua conta, decisão que não vai mudar os processos abaixo.

1. Baixe o [Firefox 3.6.21 no OldApps](mac.oldapps.com/firefox.php?app=F584444A5641DFBBEF3467BAC0010F88 "Firefox antigo") – testado e homologado para a solução abaixo
2. Instale-o em seu Mac normalmente, arrastando a aplicação para a pasta Applicatons (opte por manter uma cópia e NÃO sobrepor seu navegador atualizado)
3. Conecte o token no USB do Mac
4. Clique no menu **Firefox** > **Preferências** > **Avançado** e selecione a aba **Criptografia**. Logo depois clique no botão **Dispositivos de segurança**

<div class="wp-block-image">
<figure class="aligncenter"><img loading="lazy" decoding="async" width="611" height="429" src="/wp-content/uploads/2012/06/tecnocracia_advanced-devices.jpg" alt="Firefox &gt; Options &gt; Advanced" class="wp-image-1138" title="Firefox &gt; Options &gt; Advanced" srcset="/wp-content/uploads/2012/06/tecnocracia_advanced-devices.jpg 611w, /wp-content/uploads/2012/06/tecnocracia_advanced-devices-300x210.jpg 300w" sizes="auto, (max-width: 611px) 100vw, 611px" /></figure>
</div>

1. Na nova janela, **Device Manager**, verifique se seu token está listado na lateral esquerda. Caso não esteja, clique no botão **Load** (ou **Carregar**)

<div class="wp-block-image">
<figure class="aligncenter"><img loading="lazy" decoding="async" width="620" height="207" src="/wp-content/uploads/2012/06/tecnocracia_device-manager.jpg" alt="Firefox &gt; Options &gt; Advanced &gt; Device Manager" class="wp-image-1141" title="Firefox &gt; Options &gt; Advanced &gt; Device Manager" srcset="/wp-content/uploads/2012/06/tecnocracia_device-manager.jpg 620w, /wp-content/uploads/2012/06/tecnocracia_device-manager-300x100.jpg 300w" sizes="auto, (max-width: 620px) 100vw, 620px" /></figure>
</div>

1. Digite na primeira caixa “**Token SafeNet**” e na segunda o caminho: **/usr/local/lib/libsfntpkcs11.dylib** e clique em **OK**.\
   **OBS:** Se seu certificado estiver no SmartCard e você possuir a leitora de cartões SafeSign, os passos são os mesmos, mas no Module filename você digita outro caminho: **/usr/local/lib/libaetpkss.dylib**

<div class="wp-block-image">
<figure class="aligncenter"><img loading="lazy" decoding="async" width="388" height="155" src="/wp-content/uploads/2012/06/tecnocracia_device-manager-load.jpg" alt="Firefox &gt; Options &gt; Advanced &gt; Device Manager &gt; Load" class="wp-image-1140" title="Firefox &gt; Options &gt; Advanced &gt; Device Manager &gt; Load" srcset="/wp-content/uploads/2012/06/tecnocracia_device-manager-load.jpg 388w, /wp-content/uploads/2012/06/tecnocracia_device-manager-load-300x119.jpg 300w" sizes="auto, (max-width: 388px) 100vw, 388px" /></figure>
</div>

1. Verifique a presença de seu token na lista de dispositivos da lateral esquerda na tela de gerenciamento de dispositivos. Caso não esteja presente, reinicie o Firefox. Para usar o token, clique no Dispositivo, no botão Log In e digite a senha do certificado

<div class="wp-block-image">
<figure class="aligncenter"><img loading="lazy" decoding="async" width="620" height="237" src="/wp-content/uploads/2012/06/tecnocracia_device-manager2-complete.png" alt="Device Manager &gt; Complete" class="wp-image-1143" title="Device Manager &gt; Complete" srcset="/wp-content/uploads/2012/06/tecnocracia_device-manager2-complete.png 620w, /wp-content/uploads/2012/06/tecnocracia_device-manager2-complete-300x114.png 300w" sizes="auto, (max-width: 620px) 100vw, 620px" /></figure>
</div>

1. Na tela acima, clique em OK para voltar e clique em **Certificados** (ou **Certificates**), para verificar se seu certificado está presente e foi instalado corretamente

<div class="wp-block-image">
<figure class="aligncenter"><img loading="lazy" decoding="async" width="611" height="429" src="/wp-content/uploads/2012/06/tecnocracia_advanced-certificates.jpg" alt="Firefox &gt; Options &gt; Advanced &gt; Certificate Manager" class="wp-image-1137" title="Firefox &gt; Options &gt; Advanced &gt; Certificate Manager" srcset="/wp-content/uploads/2012/06/tecnocracia_advanced-certificates.jpg 611w, /wp-content/uploads/2012/06/tecnocracia_advanced-certificates-300x210.jpg 300w" sizes="auto, (max-width: 611px) 100vw, 611px" /></figure>
</div>

1. Em caso de sucesso, seu certificado aparecerá como na tela abaixo

<div class="wp-block-image">
<figure class="aligncenter"><img loading="lazy" decoding="async" width="620" height="264" src="/wp-content/uploads/2012/06/tecnocracia_certificate-manager.jpg" alt="Certificate Manager" class="wp-image-1139" title="Certificate Manager" srcset="/wp-content/uploads/2012/06/tecnocracia_certificate-manager.jpg 620w, /wp-content/uploads/2012/06/tecnocracia_certificate-manager-300x127.jpg 300w" sizes="auto, (max-width: 620px) 100vw, 620px" /></figure>
</div>

Agora é só acessar a página de log in da Prefeitura e escolher o seu certificado na lista que aparecerá, para ter acesso à emissão de notas fiscais, dentro do seu Mac, sem precisar rodar uma Virtual Machine ;-).

## Dicas residuais sobre o Firefox

Sempre que for usar a versão antiga, ele vai pedir pra atualizar. **Não faça isso** ou o procedimento não funcionará mais.

Após a execução da versão antiga, a versão atualizada pode dar problemas para abrir. Basta executá-la em **modo de segurança** sem precisar desativar nada. Aqui funcionou belezinha.

Você tem outras dicas sobre isso? Sabe como fazer funcionar num Firefox atualizado? Mandaí nos comentários que eu atualizo o post.
