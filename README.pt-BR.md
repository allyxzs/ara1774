# ARA 1774 — Fishing Tournament Notebook

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="ARA 1774 logo">

> Pontos, iscas e a pesagem — qual água e qual isca realmente produziram.

## O que faz

Fishing spots, baits and tournament weigh-in notebook. Edite o JSON do torneio: capturas com espécie, peso, comprimento, ponto e isca.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (determinística, offline)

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

## Como rodar

```sh
./bin/ara1774 serve
# open http://127.0.0.1:17740
./bin/ara1774 demo
./bin/ara1774 weigh exemplo/tournament.json
./bin/ara1774 grafico assets/grafico.svg
```

Python, standard library only, zero dependencies. Interface in English (default), Portuguese and Spanish — switch with the EN/PT/ES pills; the choice is saved in localStorage.

## API

`GET /api/health` → `{"ok":true,"agente":"ara1774","porta":17740}` · `GET /api/demo` · `POST /api/weigh` com o JSON de `exemplo/tournament.json`.

## Testes

```sh
python3 -m unittest discover -s tests -v
make check
```

## Privacidade

Local em primeiro lugar: o servidor escuta só em `127.0.0.1:17740`, sem telemetria, sem CDN e sem chamada externa. Seus dados ficam na sua máquina; o único armazenamento no navegador é a preferência de idioma.

## Limites honestos

Confira sempre temporadas, tamanhos mínimos, licenças e regras do torneio com a autoridade oficial; este caderno não os substitui. Manuseie e solte os peixes com cuidado.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
