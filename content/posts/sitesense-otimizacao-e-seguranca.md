---
title: 'SiteSense: o painel que eu queria ter'
slug: sitesense-otimizacao-e-seguranca
date: 2026-12-14T20:44:00-03:00
lastmod: 2026-12-14T20:44:00-03:00
categories:
  - produtos
  - internet
tags:
  - sitesense
  - seo
  - geo
  - performance
  - seguranca
  - projeto
image: /images/posts/sitesense-saude-geral.webp
imageAlt: 'SiteSense: SEO, GEO, Performance, Segurança'
description: Criei uma ferramenta para auditar e monitorar meus próprios sites em SEO, GEO, segurança e performance. Ficou boa o bastante para abrir ao público, ainda em beta.
seoTitle: 'SiteSense: SEO, GEO, Performance, Segurança'
resumo:
  - 'O SiteSense é um projeto pessoal meu: um painel que analisa e monitora sites sob quatro óticas, SEO, GEO, Segurança e Performance;'
  - Nasceu para resolver um problema meu, que era acompanhar vários sites usando três ou quatro ferramentas diferentes;
  - Além das notas, ele faz um Raio-X da infraestrutura do site e avisa quando algo importante muda de um dia para o outro;
  - Está em beta, aberto para quem quiser testar, e ainda não está sendo vendido.
comments: true
draft: false
---

No [último post](https://tecnocracia.com.br/o-fim-do-wordpress/) contei que o Tecnocracia saiu do WordPress depois de 20 anos. O que não contei é que, para tomar essa decisão com calma, eu precisava saber exatamente como estavam os meus sites. E aí começou o problema.

Pois bem: eu cuido de alguns sites. O **Tecnocracia**, o **[Garimpamos](https://garimpamos.com.br)** e mais uns outros. Para saber se estava tudo em ordem, eu abria uma ferramenta para SEO, outra para velocidade, outra para ver certificado e cabeçalhos de segurança, e mais um verificador avulso para saber se o ChatGPT e companhia conseguiam ler o site. Cada uma com sua nota, seu critério e seu histórico (quando tinha histórico). Nenhuma conversava com a outra.

Fiz o que todo desenvolvedor faz nessa hora: achei que dava para resolver num fim de semana. Não deu, claro. Mas o resultado ficou tão bom que resolvi abrir para quem quiser usar.

## Que fique claro: é um projeto pessoal

O SiteSense não é produto de empresa, não tem investidor e não tem equipe. Sou eu, no tempo livre, resolvendo uma dor que eu tinha. Roda num servidor pequeno na Oracle Cloud, com cada byte de memória contado.

Isso tem dois lados. O bom: ele faz exatamente o que eu precisava, sem enfeite. O outro: está em **beta**. Vai ter bug, vai ter nota que você vai achar estranha e vai ter coisa mudando de uma semana para outra. Por enquanto **não há cobrança**. O cadastro cai num plano gratuito, e os planos pagos ficam para depois, quando eu tiver certeza de que o produto está redondo.

## As quatro óticas

A ideia central é simples: todo site cadastrado passa por **todas** as análises, sempre. Faz sentido, porque elas se sobrepõem. O que afeta o SEO quase sempre afeta o GEO, e um site lento ou inseguro perde nos dois.

Cada ótica dá uma nota de 0 a 100, com uma lista de achados. Cada achado traz a evidência encontrada na página e a recomendação de como corrigir. E um detalhe que, para mim, importa muito: o motor de análise é **100% determinístico**. Não tem IA generativa inventando diagnóstico. Se o SiteSense diz que falta alguma coisa, ele mostra onde olhou.

<figure><img src="/images/posts/sitesense-4-oticas.webp" alt="SiteSense 4 óticas de otimização" title="SiteSense 4 óticas de otimização"><figcaption>As 4 óticas de otimização do SiteSense</figcaption></figure>

### GEO: o site está pronto para as IAs?

GEO é a sigla da vez (_Generative Engine Optimization_). Na prática, é saber se ChatGPT, Claude, Perplexity e o AI Overviews do Google conseguem acessar, entender e citar o seu site.

São **37 verificações** em seis grupos. Algumas que eu acho mais úteis:

- **Acesso dos robôs de IA:** o robots.txt libera GPTBot, ClaudeBot e PerplexityBot? O servidor responde a eles do mesmo jeito que responde a um navegador? (Você se surpreenderia com a quantidade de firewall que bloqueia esses robôs sem o dono saber.);
- **Conteúdo:** o texto responde a pergunta logo no começo? Tem data de publicação? As seções fazem sentido sozinhas?
- **Identidade do negócio:** dados estruturados de organização, contato visível, FAQ;
- **Legibilidade sem JavaScript:** se o conteúdo só aparece depois que o JavaScript roda, muita IA simplesmente não vê nada.

### SEO: o básico bem feito

O SEO tradicional continua mandando, e são **36 verificações**: indexação, robots.txt, sitemap e cobertura, título e descrição, headings, canônica, links quebrados, imagens sem texto alternativo, dados estruturados e por aí vai.

Ele também tenta deduzir a palavra-chave principal da página (a partir do título e do H1) e confere se ela aparece onde deveria. Nada de mágica: são as regras que todo mundo conhece e quase ninguém confere com frequência.

### Segurança: o que qualquer um vê de fora

Que fique claro: **não é um pentest**. O SiteSense não tenta invadir nada nem sai procurando arquivo sensível. Ele olha só o que qualquer navegador recebe ao abrir a página, e isso já diz muito. São **21 verificações**:

- **Reputação:** o domínio está em lista de phishing ou malware do Google Safe Browsing?
- **HTTPS e certificado:** o certificado é válido? Vence quando? O `http://` redireciona para `https://`? Tem HSTS?
- **TLS:** quais protocolos e cifras o servidor aceita, com uma nota própria;
- **Cabeçalhos de segurança:** CSP, X-Frame-Options, Referrer-Policy e companhia;
- **Cookies** sem as proteções básicas e o `security.txt`.

### Performance: medido de verdade

Aqui são duas fontes. A primeira são as medições feitas na própria coleta: tempo de DNS, conexão, tempo até o primeiro byte, peso da página, imagens grandes, arquivos sem compressão ou sem cache, CSS e JavaScript bloqueando a renderização. A segunda são os **Core Web Vitals** do Google PageSpeed Insights.

Juntando as duas dá para separar o que é culpa do servidor do que é culpa da página.

## O Raio-X

<figure><img src="/images/posts/sitesense-dashboard.webp" alt="SiteSense Site Dashboard" title="SiteSense Site Dashboard"><figcaption>Dashboard contendo resumo e acionáveis</figcaption></figure>

Essa foi a parte que eu mais me diverti fazendo. Além das notas, o SiteSense monta um retrato do site, sem julgar nada, só mostrando o que ele **é** e o que ele **usa**:

- **Tecnologias:** CMS (WordPress, Shopify, VTEX, Nuvemshop…), tema e plugins quando dá para identificar, framework, servidor;
- **Ferramentas externas:** Google Analytics, Tag Manager, Meta Pixel, RD Station, HubSpot, chat, meio de pagamento;
- **Hospedagem e rede:** onde está o servidor, qual provedor, se usa CDN, se tem IPv6 e HTTP/3;
- **DNS e e-mail:** quem cuida do DNS, quem cuida do e-mail e como estão **SPF, DKIM e DMARC**, coisa que quase nenhuma ferramenta de SEO mostra;
- **Domínio:** registrador, idade e, principalmente, **quando vence**.

Para quem herda um site de cliente sem documentação nenhuma, isso economiza uma tarde inteira de investigação.

## A vigia de mudanças

Uma nota boa hoje não garante nada amanhã. Um deploy desastrado pode colocar um `noindex` na home, alguém pode trocar o título sem querer, o certificado pode mudar de emissor, a página pode começar a carregar um script novo de um terceiro que ninguém conhece.

O SiteSense compara cada análise com a anterior e **avisa quando algo importante muda**. A ideia é você ficar sabendo no dia seguinte, e não um mês depois, quando o tráfego já caiu.

<figure><img src="/images/posts/sitesense-historico.webp" alt="SiteSense Histórico de avaliações" title="SiteSense Histórico de avaliações"><figcaption>Histórico de avaliações do site</figcaption></figure>

## O resto do pacote

- **Monitoramento automático:** GEO e SEO todo dia, Segurança e Performance toda semana, com gráfico de evolução de cada nota;
- **Alertas:** e-mail quando uma nota sobe ou cai 10% ou mais;
- **Resumo por e-mail:** semanal ou mensal, com a situação de todos os sites, para quem não quer abrir o painel todo dia;
- **Relatórios:** exportação em PDF, HTML e CSV, com os problemas e as recomendações separados. Útil para mostrar ao cliente (ou ao chefe) por que aquele trabalho precisa ser feito;
- **Vários sites numa conta só**, com uma visão geral de todos eles lado a lado.

## Para quem serve?

Eu fiz para mim, mas no caminho ficou claro que serve para mais gente:

- **Agências e freelancers** que cuidam de vários sites de clientes e precisam de um lugar só para ver tudo;
- **Empresas** com um ou poucos sites que querem acompanhar a saúde deles sem assinar quatro ferramentas;
- **Desenvolvedores e consultores** que precisam de um relatório técnico para justificar uma otimização;
- E quem, como eu, tem um blog ou um projeto pessoal e quer saber se está tudo em ordem.

Justiça seja feita, ele tem limitações. Nesta versão, só a **página inicial** é analisada, e sites que dependem totalmente de JavaScript para mostrar conteúdo aparecem como um problema a corrigir, não como algo que o SiteSense contorna. Análise de várias páginas está nos planos, assim como outras funcionalidades mais avançadas sob demanda.

## Quer testar?

É só entrar em [sitesense.com.br](https://sitesense.com.br/), criar uma conta e cadastrar o seu site. A primeira análise começa **assim que você confirma o e-mail**.

Como é beta, o que eu mais quero é retorno: nota que pareceu injusta, verificação que está faltando, tela confusa, bug. Tudo isso me ajuda a decidir o que vem a seguir.

E você, como acompanha a saúde dos seus sites hoje? Usa várias ferramentas ou já desistiu de acompanhar? Conta aí nos comentários.
