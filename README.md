# Nem que a Vaca Tussa

Jogo de festa para celular. Cada rodada traz uma pergunta cuja resposta é um número.
Na sua vez, você dá um lance maior que o último ou grita **"Nem que a vaca tussa!"**
para duvidar dele. Quem errar tosse. A primeira vaca a chegar no limite de tosses perde.

As regras, o uso do app e dicas de estratégia também estão dentro do jogo, no botão **Como jogar**
(na tela inicial) ou no **?** durante a partida.

## Modos

- **Jogar com amigos**: de 2 a 10 pessoas, passando o mesmo celular de mão em mão.
- **Jogar contra as vacas**: você contra 1 a 5 vacas do computador, em três níveis de esperteza.

## Regras

1. A resposta de toda pergunta é um número.
2. Um lance quer dizer "a resposta é pelo menos isso". Cada lance precisa ser maior que o anterior.
3. Em vez de dar lance, você pode gritar "Nem que a vaca tussa!" para duvidar do último lance.
4. Se a resposta for igual ou maior que o lance, quem gritou tosse. Se for menor, quem deu o lance tosse.
5. Quem tossiu começa a próxima rodada. Na rodada leiteira, quem perde tosse duas vezes.
6. A primeira vaca a chegar no limite de tosses perde. Todas as outras ganham. O limite é escolhido antes da partida, de 1 a 99.

## Perguntas

- São quase 400 perguntas, a maioria bem difícil, para ninguém acertar de primeira.
- Algumas não têm número oficial, como as batatas de uma porção grande do McDonald's. Nelas aparece o selo
  **Resposta aproximada**, e o jogo usa a estimativa mais citada.
- O jogo guarda no celular as perguntas que já saíram e dá preferência às que ainda não apareceram.
- Antes do primeiro lance da rodada, o botão **Pular pergunta** troca a pergunta por outra.

## Arquivos

| Arquivo | Para que serve |
| --- | --- |
| `jogo.html` | O jogo inteiro (perguntas, desenhos, sons e regras). É o arquivo que se edita. |
| `build.py` | Gera o `index.html` a partir do `jogo.html`. Rode `python3 build.py` depois de editar. |
| `index.html` | Versão instalável, gerada pelo `build.py`. Não edite à mão. |
| `manifest.webmanifest`, `sw.js`, `icon*` | Deixam o jogo instalável na tela inicial e funcionando sem internet. |

## Publicar e instalar no celular

O jogo é um app web (PWA). Para instalar, ele precisa estar num endereço `https`.
O GitHub Pages faz isso de graça:

1. No GitHub, abra **Settings → Pages** deste repositório.
2. Em **Source**, escolha **Deploy from a branch**. Em **Branch**, escolha `main` e a pasta `/ (root)`. Clique em **Save**.
3. Depois de um ou dois minutos, o jogo fica em https://izabelle02.github.io/NemQueAVacaTussa/
4. Abra esse endereço no celular. No Android (Chrome): menu ⋮ → **Instalar app**. No iPhone (Safari): botão de compartilhar → **Adicionar à Tela de Início**.

Depois de aberto uma vez, o jogo funciona sem internet.

## Adicionar perguntas

As perguntas ficam na lista `PERGUNTAS` no começo do `<script>` do `jogo.html`:

```js
{ c: 'Categoria', q: 'Texto da pergunta?', a: 123, n: 'Curiosidade opcional mostrada depois.' },
```

Campos opcionais:

- `d: 1` marca a pergunta como difícil. As vacas do computador também chutam mais longe nelas.
- `e: 1` marca a resposta como aproximada e mostra o selo **Resposta aproximada**.

A resposta precisa ser um número inteiro e não negativo, porque o teclado do jogo não tem vírgula nem sinal de menos.

Perguntas que começam com "Em que ano" são tratadas como anos pelas vacas do computador,
que chutam perto do ano certo em vez de chutar números aleatórios.
