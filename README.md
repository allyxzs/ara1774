# ARA 1774 — Fishing Tournament Notebook

[Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="ARA 1774 logo">

> Spots, baits and the weigh-in bag — which water and lure actually produced.

## What it does

Fishing spots, baits and tournament weigh-in notebook. Edit the tournament JSON: catches with species, weight, length, spot and bait.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (deterministic, offline)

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

## Run it

```sh
./bin/ara1774 serve
# open http://127.0.0.1:17740
./bin/ara1774 demo
./bin/ara1774 weigh exemplo/tournament.json
./bin/ara1774 grafico assets/grafico.svg
```

Python, standard library only, zero dependencies. Interface in English (default), Portuguese and Spanish — switch with the EN/PT/ES pills; the choice is saved in localStorage.

## API

`GET /api/health` → `{"ok":true,"agente":"ara1774","porta":17740}` · `GET /api/demo` · `POST /api/weigh` with the JSON shown in `exemplo/tournament.json`.

## Tests

```sh
python3 -m unittest discover -s tests -v
make check
```

## Privacy

Local-first: the server binds only to `127.0.0.1:17740`, there is no telemetry, no CDN and no external network call. Your notebook data stays on your machine; the only browser storage is the language preference.

## Honest limits

Always check local seasons, size limits, licences and tournament rules with the official authority; this notebook does not replace them. Handle and release fish carefully.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
