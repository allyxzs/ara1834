# ARA 1834 · Viajando com Crianças

[English](README.md) · **Português** · [Español](README.es.md)

![ARA 1834 demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1834 logo" width="96" align="left">

**Planejador de ritmo familiar: trechos por idade, intervalos de lanche, janelas de soneca e risco de crise.**

<br clear="left">

![ARA 1834 interface](assets/print.png)

## O que faz

- **Ritmo por idade** — duração confortável de trecho a partir da idade da criança mais nova.
- **Lanches e sonecas** — intervalos de fome, janelas de soneca e término tarde sinalizados.
- **Destaque assentos** — a fileira da família; toque num trecho para inspecionar.
- **Trilingual interface** — English (default), Portuguese and Spanish, complete in all three, selector + saved preference. / Interface completa em EN/PT/ES. / Interfaz completa en EN/PT/ES.

![Nota por parada, gerada pelo próprio agente](assets/grafico.svg)

## Exemplo real (demo determinística)

```console
$ ./bin/ara1834 demo
ARA 1834 Traveling with Kids Planner — demo (fictional data) (2026-12-18)
Score: 56/100 · Finish 14:50 · Total 380 min
Summary: 160 min · 2
Stops:
  08:30→09:20 Drive to the station (score 100.0) 35 min · snack
  09:20→11:15 Train ride, window seats (score 86.0) 95 min · screen · nap-friendly
  11:15→12:05 Bus across town (score 100.0) 40 min
  12:05→14:25 Zoo visit (score 74.0) 110 min · snack
  14:25→14:50 Tram to the hotel (score 100.0) 25 min · nap-friendly
Alert: long_stretch — Train ride, window seats
Alert: hungry_gap — Bus across town
Alert: long_stretch — Zoo visit
Recommendations: add_break, pack_snacks
```

## Como rodar

```console
./bin/ara1834 demo                      # deterministic offline demo
./bin/ara1834 pace exemplo/plano.json   # plan your own JSON
./bin/ara1834 grafico assets/grafico.svg
./bin/ara1834 serve                     # http://127.0.0.1:18340
```

Depois abra o endereço `http://127.0.0.1:18340` impresso. A interface é completa em inglês (padrão), português e espanhol, com seletor EN/PT/ES visível e preferência salva em `localStorage`.

## API local

`GET /api/health` → JSON de saúde · `GET /api/demo` → entrada demo + plano · `POST /api/plan` → plano para o seu JSON (mesmo formato de `exemplo/plano.json`).

## Testes

`make check` roda a suíte completa (regras do núcleo, dicionários trilíngues com o mesmo conjunto de chaves, READMEs linkados), confere `assets/grafico.svg` byte a byte contra o comando `grafico` e roda a demo mais o arquivo de exemplo.

## Privacidade

Tudo roda na sua máquina, só em `127.0.0.1`: sem conta, sem telemetria, sem rede externa, zero dependências (só biblioteca padrão). Seus dados nunca saem da máquina.

## Limites honestos

Limites honestos: cada criança é diferente; as regras de trecho e lanche aqui são heurísticas grosseiras de planejamento, não conselho médico nem de criação. Confie no seu conhecimento dos seus filhos acima de qualquer nota.

## Licença

MIT — veja [LICENSE](LICENSE).
