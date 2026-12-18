# ARA 1834 · Viajando con Niños

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![ARA 1834 demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1834 logo" width="96" align="left">

**Planificador de ritmo familiar: tramos por edad, intervalos de merienda, ventanas de siesta y riesgo de crisis.**

<br clear="left">

![ARA 1834 interface](assets/print.png)

## Qué hace

- **Ritmo por edad** — duración cómoda de tramo según la edad del niño más pequeño.
- **Meriendas y siestas** — intervalos de hambre, ventanas de siesta y final tarde señalados.
- **Destacado asientos** — la fila familiar; toca un tramo para inspeccionarlo.
- **Trilingual interface** — English (default), Portuguese and Spanish, complete in all three, selector + saved preference. / Interface completa em EN/PT/ES. / Interfaz completa en EN/PT/ES.

![Nota por parada, generada por el propio agente](assets/grafico.svg)

## Ejemplo real (demo determinista)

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

## Cómo ejecutarlo

```console
./bin/ara1834 demo                      # deterministic offline demo
./bin/ara1834 pace exemplo/plano.json   # plan your own JSON
./bin/ara1834 grafico assets/grafico.svg
./bin/ara1834 serve                     # http://127.0.0.1:18340
```

Luego abre la dirección `http://127.0.0.1:18340` impresa. La interfaz es completa en inglés (predeterminado), portugués y español, con selector EN/PT/ES visible y preferencia guardada en `localStorage`.

## API local

`GET /api/health` → JSON de salud · `GET /api/demo` → entrada demo + plan · `POST /api/plan` → plan para tu JSON (mismo formato que `exemplo/plano.json`).

## Pruebas

`make check` ejecuta la suite completa (reglas del núcleo, diccionarios trilingües con el mismo conjunto de claves, READMEs enlazados), verifica `assets/grafico.svg` byte a byte contra el comando `grafico` y ejecuta la demo más el archivo de ejemplo.

## Privacidad

Todo funciona en tu máquina, solo en `127.0.0.1`: sin cuenta, sin telemetría, sin red externa, cero dependencias (solo biblioteca estándar). Tus datos nunca salen de la máquina.

## Límites honestos

Límites honestos: cada niño es distinto; las reglas de tramo y merienda aquí son heurísticas aproximadas de planificación, no consejo médico ni de crianza. Confía en tu conocimiento de tus hijos por encima de cualquier nota.

## Licencia

MIT — ver [LICENSE](LICENSE).
