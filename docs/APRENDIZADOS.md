# OBW Lead Lab — o que aprendemos

Este projeto guarda o motor de **Lead** e de **Acid** que viveu dentro do Offbeat Beginner's Workbench
(dezembro de 2026, rodadas 1 a 11) e foi retirado para a ferramenta voltar a ser só de baixo. Aqui ficam o
código, o app completo na última versão com os synths, as amostras de áudio, os relatórios dos especialistas e
os scripts de medição.

## Resumo em uma frase

O que soa bem no psytrance é **um motivo curto sobre as notas de repouso, cortado (staccato), com respiro e com
o eco respondendo**; o que soa estranho é **legato, passinhos pela escala, sequências pela escala e harmonia
implícita contra o drone**.

---

## O que funciona

### Microphrases (o tipo que sempre soou bem)
- Frase de 1 compasso: arpejo de colcheias (5–7 notas) sobre a escada de repouso (tônica, 3ª, 5ª, oitava),
  com um acento de oitava e no máximo uma nota de cor de passagem.
- Gate curto (cerca de 1,3 semicolcheia).
- Um compasso de ar depois de cada frase, preenchido por um **eco ping-pong de 3/16** (realimentação 0,5,
  filtro 3,2 kHz, pan ±0,7). O eco é a "resposta": frase + eco já é pergunta e resposta.
- A frase sempre termina na tônica ou na 5ª, porque é essa a nota que o eco repete.
- Variação a cada repetição: o acento de oitava muda de lugar, a resposta inverte o fim do arpejo, os
  compassos 9–16 trocam o ritmo e espelham o arpejo. As 8 frases de 16 compassos saem diferentes em 79% das
  seeds.
- Notas dos especialistas (renders): 6,5 a 7,5.

### O drone é a harmonia
- O baixo nunca sai da tônica, então **a harmonia é o drone**, não acordes.
- Tônica e 5ª são casa; a 3ª é cor (aparece em movimento, não para segurar); o resto é tensão.
- Toda tensão resolve por passo: b2→1, b6→5, 4→3, 7→1.
- Frase, nota longa, throw e eco só param na tônica ou na 5ª. Medido: frases terminando em tensão caíram de
  57% para 2%.

### Escalas
- **Phrygian dominant** (padrão), **Phrygian** e **Harmonic minor**. A pentatônica, a menor natural e a dórica
  foram retiradas por não serem de psytrance (decisão do usuário, confirmada pela pesquisa).

### Gerar vários candidatos e escolher
- 8 candidatos por seed, pontuados por: resolução das tensões, proporção de passos, intervalos feios
  (trítono, 7ª, maior que oitava), extensão, clímax nos compassos 9–12, final na tônica, nenhuma nota acima de
  35% do total.
- Corta os padrões péssimos; não garante os excelentes (a pesquisa diz o mesmo).

### Ritmos de que o usuário gostou
- O agrupamento **3+3+2** (tresillo, P23 da rodada 7) e as **células ímpares** de 5 ou 7 semicolcheias que
  atravessam a barra de compasso (P02). Mas o 3+3+2 em tudo cansa: a acentuação passou a ser sorteada por
  seed.
- Repetição **de frase para frase** (com respiro) gruda; repetição de compasso para compasso não.

### Acid — "Follow the bass" (o efeito que fica lindo)
Ver a seção própria abaixo.

---

## O que não funciona (e por quê)

| Tentativa | Problema | Evidência |
|---|---|---|
| Progressão de acordes implícita sobre o pedal (i → X → Y) | Uma nota "do acorde" é tensão contra o drone e soa como nota errada | Relatório de pesquisa; 54% dos finais em tensão antes da troca |
| Sequência pela escala (compasso 2 = compasso 1 deslocado) | Desloca os repousos: 7-4-0 vira 8-5-1, "quase igual, só que errado" | Teórico, rodada 10 |
| Linhas legato por passos, notas longas | Soa como pad lento, não como lead; mascara o baixo | Analista: 41% de passos no C&R contra 16% no Micro |
| Frases inteiras em silêncio, throw no compasso 1 | O gancho some; 15 padrões com compasso vazio tiveram média 3,4 contra 6,0 | Produtor, rodada 7 |
| Compassos "toco" (uma nota e 12 semicolcheias de nada) | Sensação robótica de "para e volta" | Rodada 7 |
| Muitas regras de correção empilhadas (antiestagnação, juntas, ajustes) | A linha engessa e gruda em G# e D# | Usuário: "engessado"; tônica + 5ª em 55% |
| Proibir notas repetidas e vai-e-vem | Martelar a tônica e o vai-e-vem tônica–b2 são idioma do psy | Pesquisa (earworms têm mais repetição) |
| Clímax subindo para o agudo | O usuário reclamou de lead agudo demais | Rodadas 1 e 7 |
| Respiro seco e mono no C&R | O vão soa como buraco; precisa de eco | Analista de mix: side/mid −29 dB contra −17 dB no Micro |
| Ritmo colado no bumbo e no baixo | 96% das notas onde bumbo ou baixo batem: o lead vira parte do groove | Analista de mix, rodada 11 |
| Ferramenta genérica com muitos controles | Regras opostas por estilo; virou acúmulo de exceções | Decisão: tipos de lead focados |

---

## Call & Response: onde parou
- Reconstruído "do jeito Microphrases com resposta cantada": por 2 compassos, uma pergunta curta (4–5 notas na
  grade de colcheias, sobre notas de repouso), respiro, e uma resposta de 2–3 notas que chega por passo através
  de uma nota de cor, com eco suave nas pontas.
- Forma A A' B A'': a pergunta volta igual nos compassos 1, 5 e 13; a frase B sobe até ficar uma 3ª menor acima
  de tudo nas frases A e toca 1,5 dB mais forte.
- Ainda soava "estranho" para o usuário na rodada 10; a rodada 11 (eco nas pontas, respostas por passo,
  perguntas fora da grade) não chegou a ser avaliada por ele antes da retirada.
- Próximas ideias dos especialistas (rodada 11, ainda não feitas): subir o registro uma oitava (o lead em
  G#2–D#3 senta em cima do Reese), sidechain leve do lead com o baixo, nota de pico segurada uma vez no B,
  limitar as semicolcheias ímpares a 15–25%.

## Ideias que ficaram para depois
- Tipo **Goa Riff**: semicolcheias rolando em células de 5, 6 ou 7 sobre 3–4 notas, vida nos acentos, filtro e
  mutação lenta (o "slip" dos sequenciadores Turing Machine e Marbles).
- Tipo **Pedal Riff**: uma linha que anda alternando com uma nota fixa.
- Uma ferramenta só de lead, com exportação MIDI (no Workbench o lead e o acid eram só preview, nunca entraram
  no MIDI).

---

## Como funciona o "Follow the bass" do Acid

O Acid é uma linha de semicolcheias no estilo TB-303. O segredo do "Follow the bass" é que **ele não tem
harmonia própria: ele se transpõe, tempo a tempo, para a nota que o baixo está tocando**.

1. **Âncora por tempo.** Para cada tempo (4 por compasso), o motor procura a primeira nota do baixo que começa
   dentro daquele tempo e anota o grau dela em relação à tônica (0 = tônica, 7 = 5ª, 10 = 7ª menor...). Sem
   nota naquele tempo, a âncora é a tônica. No modo **Free**, a âncora é sempre a tônica.
2. **Um padrão melódico em funções, não em notas.** O acid tem 4 padrões de 8 passos escritos em funções:
   0 = tônica, 1 = a nota acima da tônica, 2 = a 3ª, 4 = a 5ª, 7 = a oitava. Por exemplo
   `[0, 0, 4, 0, 0, 7, 0, 1]`: tônica, tônica, 5ª, tônica, tônica, oitava, tônica, 2ª.
3. **A transposição.** Cada semicolcheia toca a função do padrão **somada à âncora daquele tempo**, e o
   resultado é encaixado na escala do lead (a nota da escala mais próxima). Então, quando o baixo vai para a 5ª,
   o desenho inteiro do acid sobe junto e passa a girar em torno da 5ª. Acid e baixo andam juntos, em
   "harmonia paralela". É por isso que soa tão integrado: o acid comenta cada movimento do baixo sem nunca
   brigar com ele.
4. **Registro fixo.** As notas ficam numa oitava (duas oitavas acima da tônica); o que passa disso dobra uma
   oitava para baixo, então o acid nunca dispara para o agudo.
5. **Ritmo.** Células de 2 compassos com dois ritmos de 16 passos (por exemplo `xx.xxx.xxx.xxx.x`); as
   pausas no meio das semicolcheias dão o balanço.
6. **Acentos e slides.** Acento em toda semicolcheia na posição "e" do tempo (exatamente onde o baixo offbeat
   bate) mais 20% de acentos aleatórios. 18% das notas fazem **slide** (portamento) para a semicolcheia
   seguinte, se ela estiver colada.
7. **O som.** Onda dente de serra; filtro passa-baixa com **ressonância alta (Q 14)** que começa aberto (2,4×
   mais nas notas acentuadas) e fecha para 35% em 130 ms; um passa-alta em 140 Hz tira o grave. O corte geral do
   filtro abre e fecha num ciclo de 16 compassos (cosseno). É a receita clássica da 303: ressonância + envelope
   curto + acento + slide.
8. **Mudanças de frase.** Nos pontos de virada da frase (os fills), o acid troca para um segundo padrão
   melódico, então ele acompanha também a forma do baixo.

O código está em `engine/synth-events.js` (bloco "acid") e `engine/synth-audio.js` (função `acidSyn`).

---

## Números de referência (30 seeds, mesmas seeds em todas as medições)

| | Rodada 7 | C&R rodada 9 | C&R rodada 11 | Micro |
|---|---|---|---|---|
| Notas de repouso | 63% | 63% | 84% | 83% |
| Passos (1–2 semitons) | 40% | 41% | 21% | 18% |
| 3ªs, 4ªs e 5ªs | — | 9% | 60% | 62% |
| Silêncios de 2 tempos ou mais / 16 compassos | — | 2,2 | 13 | 7 |
| Notas fora da grade do bumbo/baixo | — | 4% | 29% | 11% |
| Intervalos feios | — | — | 1,8% | 1,7% |
