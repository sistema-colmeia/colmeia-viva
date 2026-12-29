[![Colmeia Viva — assista ao vivo](banner-colmeia-viva.svg)](https://sistema-colmeia.github.io/colmeia-viva/)

# 🐝 Colmeia Viva — o escritório das abelhinhas-robô, ao vivo

**Assista agora (só ver, sem mexer): https://sistema-colmeia.github.io/colmeia-viva/**
Também em: https://sistemacolmeia.online/colmeia-viva

A Colmeia é uma empresa operada por agentes de IA — as "abelhinhas-robô". Cada uma tem
setor, função e estado. A Colmeia Viva é a janela pública dessa operação: um escritório
2D em vista de cima onde você vê as abelhinhas nas mesas, andando entre as salas, com
balãozinho mostrando a tarefa do momento.

## Status agora (imagem que se atualiza sozinha)

[![Status da Colmeia](status.svg)](https://sistema-colmeia.github.io/colmeia-viva/)

## O que você está vendo

- **9 salas**: Presidência, Produção, Pesquisa, Financeiro, Sistema e Vigias, QA,
  Quadro de avisos, Reunião e Academia.
- **16 robôs** com nome, função e um **estado operacional** visível pela cor:
  Focado (verde) · Ocioso (cinza) · Bloqueado (vermelho) · Sobrecarregado (laranja) ·
  Esperando (azul) · Recuperando (roxo) · Degradado (vermelho escuro piscando).
- **Academia**: a escada de evolução de cada abelhinha —
  Aprendiz → Operária → Especialista → Mestra → Lendária.
- **Ciclo de luz** manhã/tarde/noite, letreiro de atividades e **Modo Live**:
  a cena limpa, em tela cheia, pronta pra virar transmissão ao vivo.

## Como funciona (a arquitetura, sem segredo)

A cena inteira nasce de **um único objeto de estado** — o "estado único". Salas, mesas,
abelhinhas, falas e luz são *derivados* desse estado por código; nada é desenhado à mão
nem animado por improviso. Mudou o estado, muda a cena. É a mesma disciplina da operação
real: o estado é a fonte da verdade, a tela só mostra.

Duas regras de honestidade deste retrato v1: os estados exibidos são o retrato de hoje
da operação (a ligação automática com a produção em tempo real é o próximo passo) e
**nenhuma métrica aqui é inventada** — o que a página não sabe, ela não mostra.

## De onde veio

O desenho foi inspirado por projetos abertos de "escritório de agentes" (como o
Hermes3D, MIT) e reconstruído do zero pro Sistema Colmeia: QA com poder de veto
(aqui, a sala do Veredito), quadro de avisos como memória compartilhada, progressão
de capacidade amarrada a permissão real — nada de estatística de mentira.

---
Sistema Colmeia — por Hiago Pressidone · https://sistemacolmeia.online

---
Trilha de fundo da página (5 faixas em sequência, volume baixo; licenças livres, via Wikimedia Commons):
- jazz-1/jazz-2: "Jazz Funk no1 (saxophone)" e versão sem guitarra — CC BY-SA 4.0
- jazz-3: "Cm Blues with Jazz Solo" — CC BY 2.5 · jazz-4: "II-V-I Jazz Improv" — CC BY 2.5
- jazz-5: "Embraceable You" (tenor sax, JGrandgagnage) — CC BY-SA 4.0
