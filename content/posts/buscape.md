---
title: "Novo Plugin Buscapé Everywhere"
slug: "buscape"
date: 2007-03-21T00:18:37-03:00
lastmod: 2023-04-07T21:23:21-03:00
description: "O Buscapé EveryWhere está em sua versão 2.0 , com uma série de implementações que permitem uma maior flexibilidade no uso, otimização nos resultados e nos…"
categories: ["negocios"]
tags: ["afiliados", "buscape", "plugin", "Problogger", "rentabilizar", "wordpress"]
wpId: 61
comments: false
---

<div class="wp-block-image">
<figure class="aligncenter"><img decoding="async" src="/wp-content/uploads/2007/03/img-descontinuado.png" alt="img-descontinuado"/></figure>
</div>

O **Buscapé EveryWhere** está em sua **versão 2.0**, com uma série de implementações que permitem uma maior flexibilidade no uso, otimização nos resultados e nos ganhos do afiliado. Características do plugin em sua versão 2.0:

- Inserir links de comparação de preços dentro do seu texto através de inserção das tags \[ BP \]texto\[ /BP \];
- Inserir listas de comparação de preços no formato \[ BL \]texto,texto,texto\[ /BL \];
- Definir se o link para o texto \[ BP \] deve ser exibido inline (dentro do próprio texto);
- Definir se o texto inserido em \[ BP \] deve aparecer na lista \[ BL \] abaixo do texto;
- Definir se deve ser exibida uma lista pré-definida \[ BL \] nos posts onde não existam links para o Buscapé (ideal para posts antigos);
- Randomizar a lista, baseada em uma seqí¼ência de listas definidas no plugin;
- Definir se o link deve abrir em nova janela ( target = \_blank )
- Rastrear o clique do usuário, mapeando os termos com a utilização do Google Analytics; (1.0)
- Fazer tudo isso numa interface dentro de Options -> Buscapé no Admin;
- Escolher se os links do Buscapé serão exibidos em Posts, Páginas e Feeds – individualmente;
- Adiciona automaticamente o rel=”external nofollow” aos links, seguindo o conselho de SEO para links patrocinados; (2.0)
- Três opções de métricas de clicks: ferramenta interna, Google Analytics, Click Tracker; (2.0)
- Possibilidade de definição de categorias para melhor apresentar resultados nas buscas e otimizar ganhos; (2.0)
- Possibilidade de exibição de texto diferente do termo da busca (Ex: Exibir “MP3 Player da Apple” e buscar por “ipod”); (2.0)
- Definição de Classe CSS para os links de comparação (personalização do link); (2.0)
- Utilização de rótulos ou números nas categorias, com edição no admin; (2.0)
- O link da lista alterna-se entre Buscapé e Bondfaro, otimizando os ganhos; (2.0)
- Configuração permite uso no Brasil, Argentina e México; (2.0)
- Integração com o restante da Família EW

## Antes de baixar o plugin

Uma breve explicação se faz necessária. Os plugins da versão 2.0 da Família EveryWhere são suportadas. Isso significa que ao utilizá-la você concorda em contribuir para o desenvolvimento do mesmo, da seguinte forma: apenas na lista de links do rodapé, um dos links apresentados (aleatoriamente) conterá um código afiliado diferente do seu. Esse código fará com que aquele click seja contabilizado para o autor do plugin, ou seja, eu. Isso é uma forma de rentabilizar o desenvolvimento de mini-aplicações que são distribuídas gratuitamente e que tornarão a sua rotina muito melhor. Caso não esteja de acordo, por favor, utilize a versão 1.3, que continuará disponível sem ônus.\
\[download id=”2″\]

## Instalação

<ol class="wp-block-list">
<li>Baixe o arquivo compactado<a title="Plugin Buscapé Everywhere - Manoel Netto" href="/wp-content/uploads/2007/03/buscape_ew.zip"><br></a></li>
<li>Descompacte-o e faça upload do arquivo <em>buscape_ew.php</em> para a pasta <em>wp-content/plugins</em></li>
<li>Acesse o admin do WordPress e ative o plugin na lista</li>
</ol>

## Configuração

1. Acesse Opções -> Buscapé
2. Preencha os dados conforme explicação abaixo:

> 1. **País** : Brasil é padrão, mas pode-se usar Argentina / México
> 2. **Código de Afiliado** : O número de identificação do seu site no Buscapé
> 3. **Texto antes** e **Texto depois** : A frase que envolverá a lista de links depois do texto
> 4. **Classe CSS** : Classe para formatação dos links de comparação
> 5. **Exibir links inline** : Se selecionado, os links de comparação estarão \[BP\]presentes\[/BP\] no meio do texto. Como na frase anterior.
> 6. **Exibir links no fim do texto** : Se selecionado, todas as tags \[ BP \] definidas no seu texto, aparecerão em forma de lista no fim do texto.
> 7. **Exibir lista pré-determinada** : Se não houver uma lista definida, será exibida uma das definidas na caixa de texto seguinte.
> 8. **Seções de exibição** : Pode-se definir se Posts, Páginas e Feeds, individualmente, exibirão os links
> 9. **Lista de links pré-definida** : Siga o exemplo. Separe as listas por linha e os termos com vírgula
> 10. **Rótulos de Categorias** : Você pode definir termos para serem associados aos IDs das categorias, para não precisar memorizá-los. Por exemplo: Ao invés de digitar *\[ BP \]Sony Vaio:**6424**\[ /BP \]*, você pode usar *\[ BP \]Sony Vaio:**Notebook**\[ /BP \]*
> 11. **Ferramenta de Métrica** : Para saber as palavras mais clicadas você pode usar a ferramenta interna de redirecionamento, o Google Analytics ([detalhes](/mapeando-cliques-e-buscas-com-o-analytics/ "Tecnocracia: Mapeando cliques e buscas com o Google Analytics")) ou o Click Tracker
> 12. **Abrir em nova janela** : Selecione para usar o *target=blank*
> 13. **Adicionar rel=’nofollow’** : opção padrão
> 14. **Integrar com a Família EveryWhere** : Ao selecionar, o plugin pode ser utilizado em conjuntos com outros plugins EW, rentabilizando de formas diferentes os posts, páginas e feeds por exemplo;

## Utilização

- Para gerar os links de comparação de preço, basta utilizar as pseudo-tags \[ BP \] e \[ BL \]. Ambas possuem a mesma sintaxe, porém funções diferentes. A pseudo-tag BP cria um link no local onde estiver no texto e a BL cria uma lista no final do post. As formas de utilização são as seguintes:
- Para fazer um link simples, consultando pelo termo “mp3” no Buscapé/Bondfaro, basta adicionar \[ BP \]mp3\[ /BP \] (sem os espaços). Resultado: \[BP\]mp3\[/BP\];
- Para exibir um link com a palavra “mp3”, mas consultar pelo termo “ipod”, use dessa forma: \[ BP \]mp3\|ipod\[ /BP \]. Resultado: \[BP\]mp3\|ipod\[/BP\];
- Para direcionar uma palavra para uma categoria, buscando um termo, use: \[ BP \]Sony:6424\[ /BP \]. O exemplo gerará um link em \[BP\]Sony:6424\[/BP\] direcionando para a categoria 6424 (Notebooks). Você pode substituir o número pelo termo associado no admin. Exemplo: \[ BP \]Sony:Notebook\[ /BP \];
- As categorias podem ser colocadas também dentro da pseudo-tag. Isso é muito útil para listas, quando queremos direcionar vários termos para uma só categoria. Exemplo: \[ BL:DVDs \]Ana Carolina, Ivete Sangalo, Maria Rita\[ /BL \]. Resultado: \[BP:DVDs\]Ana Carolina, Ivete Sangalo, Maria Rita\[/BP\]. *\***Observação**: Se você usar o BL sua lista vai para o final do post. Com o BP a lista fica no local onde você escreveu;*
- Você pode combinar recursos para melhor otimizar seus resultados. Exemplo: \[ BP \]mp3:18\|ipod\[ /BP \]. Resultado:\[BP\]mp3:18\|ipod\[/BP\].

É isso! O plugin é gratuito e de código aberto. Você pode ajudar a mantê-lo enviando sugestões ou alterações no código para as próximas atualizações.
