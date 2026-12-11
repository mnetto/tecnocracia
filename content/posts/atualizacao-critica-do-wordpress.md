---
title: "A chaparia continua a mesma, mas o motor tá novinho,viu?"
slug: "atualizacao-critica-do-wordpress"
date: 2008-02-08T10:47:46-02:00
lastmod: 2008-11-22T20:14:11-03:00
description: "Depois de um tempão sem atualizar a versão do Wordpress desse blog aqui, resolvi meter as caras ontem altas horas da noite para finalmente migrar da falecida 2.1.2 para a vitaminada 2.3.3 (é amigos, em casa de ferreiro, o espeto é de pau mesmo)."
categories: ["internet"]
tags: ["atualização", "dica", "Tecnocracia", "tutorial", "wordpress"]
wpId: 288
comments: false
---

<p><img loading="lazy" decoding="async" src="http://img517.imageshack.us/img517/3255/thumbwordpresslogocristof4.jpg" alt="Wordpress Logo" align="right" border="0" height="200" hspace="5" width="200" />Depois de um tempão sem atualizar a versão do <strong>WordPress</strong> desse blog aqui, resolvi meter as caras ontem altas horas da noite para finalmente migrar da falecida 2.1.2 para a vitaminada 2.3.3 (é amigos, <strong>em casa de ferreiro, o espeto é de pau</strong> mesmo).</p>

Após uma pequena confusão com um dos plugins (*Category Visibility*, que usava a antiga hierarquia de categorias do WP), desabilitá-lo e encontrar um substituto, o restante foi apenas ajustar pequenos detalhes. Quer uma dica de como fazer o procedimento sem (muita) dor? Lá vai a **receita de bolo**:

1. Crie um subdomínio qualquer, algo como teste.seublog.com
2. Copie a sua base de dados do WP com outro nome, duplicando-a
3. Baixe a versão mais atual do WordPress e envie para esse subdomínio (FTP)
4. Copie, do seu domínio atual, a pasta wp-content e o arquivo wp-config.php e envie para o subdomínio criado (esse passo você pode executar por SSH ou FTP \[vai demorar mais\])
5. Edite o seu arquivo wp-config.php e mude o nome da base de dados para a segunda, duplicada no passo 2
6. Acesse a sua base de dados duplicada e edite a tabela wp-options, mudando qualquer referência ao seu dominio atual pelo seu subdomínio (passo importante)
7. Agora acesse o endereço do subdomínio completando com /wp-admin/upgrade.php. Exemplo: http&#58;//teste.seudominio.com/wp-admin/upgrade.php. Siga os passos indicados (basta 1 clique)
8. Verifique se o blog irá funcionar, acesse o admin e verifique upgrades de plugins, etc. Resumindo, faça uma faxina geral em seu blog enquanto está no subdomínio
9. Constatou que está tudo certo? Feche as telas do WP, acesse novamente o seu banco de dados e altere novamente, dentro do wp-options, os valores editados no passo 6, colocando seu domínio real de volta ao seu local de direito
10. O passo final e mais importante: renomeie (por FTP ou SSH) as pastas principais do seu domínio e subdominio, invertendo as duas. Aqui é preciso ter o máximo de atenção, pois provedores de hospedagem são diferentes e nem sempre você irá encontrar a mesma estrutura. Então vamos aos casos:
    1. **Caso 1**: Seu domínio e subdomínio estão numa mesma pasta de usuário. Moleza, basta renomear a pasta seudominio.com para old.seudominio.com e depois renomear a pasta teste.seudominio.com para seudominio.com.
    2. **Caso 2**: Seu subdomínio é uma pasta dentro do seu domínio. Crie uma pasta old ou backup e mova todos os arquivos (menos a pasta do seu subdomínio, óbvio) para dentro dessa nova pasta criada. Depois disso, mova todos os arquivos da pasta de seu subdominio para a pasta principal.
    3. **Caso 3**: Seu subdominio foi criado com um novo usuário e por isso você não enxerga a pasta por FTP. Nesse caso só dá pra fazer o procedimento por SSH. Renomeie a pasta public_html para public_html_old dentro da home de seu domínio e copie a pasta public_html do seu subdomínio para substituí-lo.
11. Acesse o seu blog no endereço definitivo e veja se fez alguma besteira.

Caso não queira arriscar – recomendo, se você não entendeu pelo menos 90% do que foi escrito acima – use um plugin para WordPress chamado [InstantUpgrade](http://portalwordpress.com.br/wp/instantupgrade-wordpress-plugin/ "Portal WordPress : Plugin InstantUpgrade") (por que as pessoas sempre deixam a solução mais simples por último?).

**Lembre-se**: <u>SEMPRE</u> faça backups de seus arquivos e base de dados antes de qualquer procedimento de atualização. Não subestime os imprevistos.

Ah! Por favor, se você encontrar algum erro dentro do Tecnocracia, me avise por e-mail ou faça um comentário nesse texto. Agradeço muito.
