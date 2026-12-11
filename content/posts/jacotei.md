---
title: "Novo Plugin JáCotei Everywhere"
slug: "jacotei"
date: 2007-04-04T14:21:29-03:00
lastmod: 2023-04-07T21:16:07-03:00
description: "Aproveitando a estrutura do Buscapé Everywhere , estou disponibilizando para vocês a versão do JáCotei Everywhere , com as seguintes características…"
categories: ["internet"]
tags: ["afiliados", "jacotei", "plugin", "Problogger", "rentabilizar", "wordpress"]
wpId: 86
comments: false
---

<div class="wp-block-image">
<figure class="aligncenter"><img decoding="async" src="/wp-content/uploads/2007/03/img-descontinuado.png" alt="img-descontinuado"/></figure>
</div>

Aproveitando a estrutura do **Buscapé Everywhere**, estou disponibilizando para vocês a versão do **JáCotei Everywhere**, com as seguintes características:

- Inserir links de comparação de preços dentro do seu texto através de inserção das tags \[ BP \]texto\[ /BP \];
- Inserir listas de comparação de preços no formato \[ BL \]texto,texto,texto\[ /BL \];
- Definir se o link para o texto \[ BP \] deve ser exibido inline (dentro do próprio texto);
- Definir se o texto inserido em \[ BP \] deve aparecer na lista \[ BL \] abaixo do texto;
- Definir se deve ser exibida uma lista pré-definida \[ BL \] nos posts onde não existam links para o Buscapé (ideal para posts antigos);
- Randomizar a lista, baseada em uma sequência de listas definidas no plugin;
- Definir se o link deve abrir em nova janela ( target = \_blank )
- Rastrear o clique do usuário, mapeando os termos com a utilização do Google Analytics
- Fazer tudo isso numa interface dentro de Options -> Buscapé no Admin
- Escolher se os links do Buscapé serão exibidos em Posts, Páginas e Feeds – individualmente
- Possibilidade de definir uma categoria padrão para um termo ou lista. Ex: \[ BP:1 \]termo\[ /BP \], \[ BL:1 \]termos\[ /BL \]
- Possibilidade de definir categorias em cada termo da lista \[ BL \]termo:1\[ /BL \]

\[**UPDATE**\] 18 de Abril de 2007

- Inserção de rel=”nofollow” é opcional
- Integração com o restante da Família EW

## Download da versão correta

Os arquivos estão divididos em **Versão 1.x** e **[Versão 2.x](/plugins-da-familia-everywhere-entram-na-versao-20/)**. As versões derivadas da 2 são suportadas, ou seja, em todos os blocos de link \[ BL \], um dos links aleatoriamente escolhido conterá o meu código de afiliado.

**Instalação**

1. Baixe o arquivo compactado \[Ver1.1 – 11/04/2007\]
2. Descompacte-o e faça upload para a pasta wp-content/plugins
3. Acesse o admin do WordPress e ative o plugin na lista
4. Baixe o arquivo com todas as categorias do JáCotei \[04/04/2007\]

**Configuração**

1. Acesse Opções -> JáCotei
2. Preencha os dados conforme explicação abaixo:

> 1. **Código de Afiliado** : O número de identificação do seu site no JáCotei
> 2. **Texto antes** e **Texto depois** : A frase que envolverá a lista de links depois do texto
> 3. **Exibir links inline** : Se selecionado, os links de comparação estarão presentes no meio do texto. Como na frase anterior.
> 4. **Exibir links no fim do texto** : Se selecionado, todas as tags \[ BP \] definidas no seu texto, aparecerão em forma de lista no fim do texto.
> 5. **Exibir lista pré-determinada** : Se não houver uma lista definida, será exibida uma das definidas na caixa de texto seguinte.
> 6. **Lista de links pré-definida** : Siga o exemplo. Separe as listas por linha e os termos com vírgula
> 7. **Seções de exibição** : Pode-se definir se Posts, Páginas e Feeds, individualmente, exibirão os links
> 8. **Abrir em nova janela** : Selecione para usar o target=blank
> 9. **Adicionar rel=’nofollow’** : Selecione para não ser indexado pelo Google
> 10. **Integrar com a Família EveryWhere** : Ao selecionar, o plugin pode ser utilizado em conjuntos com outros plugins EW, rentabilizando de formas diferentes os posts, páginas e feeds por exemplo;
> 11. **Mapear clicks** : Ao selecionar, o plugin incluirá o código do Google Analytics para mapear o clique do usuário no termo. No campo **Pasta**, defina um termo fácil de visualizar no GA. [Mais detalhes do procedimento](/mapeando-cliques-e-buscas-com-o-analytics/).

É isso! O plugin é grátis, pode ser modificado e redistribuido da mesma forma, gratuito. Se você fizer alguma modificação interessante, deixe-me saber.
