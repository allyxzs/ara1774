# ARA 1774 — Fishing Tournament Notebook

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="ARA 1774 logo">

> Puntos, cebos y el pesaje — qué agua y qué señuelo produjeron de verdad.

## Qué hace

Fishing spots, baits and tournament weigh-in notebook. Edita el JSON del torneo: capturas con especie, peso, longitud, punto y cebo.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (determinista, sin conexión)

```text
catches 7 | legal 6 | undersize flagged 1
bag 1: peacock bass 3.40 kg at north reeds on jig
bag 2: largemouth bass 2.85 kg at north reeds on jig
bag 3: peacock bass 2.10 kg at fallen timber on spinnerbait
bag 4: largemouth bass 1.90 kg at north reeds on soft plastic
bag 5: largemouth bass 1.60 kg at dam wall on crankbait
weigh-in bag (top 5) 11.85 kg | total 13.45 kg | avg length 42.1 cm
best spot north reeds (8.15 kg) | best bait jig (6.25 kg)
next fish to beat for the bag: 1.60 kg
```

## Cómo ejecutarlo

```sh
./bin/ara1774 serve
# open http://127.0.0.1:17740
./bin/ara1774 demo
./bin/ara1774 weigh exemplo/tournament.json
./bin/ara1774 grafico assets/grafico.svg
```

Python, standard library only, zero dependencies. Interface in English (default), Portuguese and Spanish — switch with the EN/PT/ES pills; the choice is saved in localStorage.

## API

`GET /api/health` → `{"ok":true,"agente":"ara1774","porta":17740}` · `GET /api/demo` · `POST /api/weigh` con el JSON de `exemplo/tournament.json`.

## Pruebas

```sh
python3 -m unittest discover -s tests -v
make check
```

## Privacidad

Local primero: el servidor escucha solo en `127.0.0.1:17740`, sin telemetría, sin CDN y sin llamadas externas. Tus datos quedan en tu máquina; el único almacenamiento del navegador es la preferencia de idioma.

## Límites honestos

Revisa siempre temporadas, tallas mínimas, licencias y reglas del torneo con la autoridad oficial; este cuaderno no los sustituye. Manipula y libera los peces con cuidado.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
