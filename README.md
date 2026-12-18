# ARA 2078 — Fusion Energy Futures Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Spin the tokamak ring: milestones, wall materials and grid scenarios, without the hype.

## What it does

Computes a toy Lawson triple product, Q, fusion and net-electric power, wall-material score, plants needed for a grid demand and milestone progress for a fusion scenario you describe.

![print](assets/print.png)

![chart](assets/grafico.svg)

## Real demo output

```json
{
  "agent": "ara2078",
  "referenceDate": "2026-12-18",
  "input": {
    "tempMK": 150,
    "confinementS": 3.0,
    "density20": 1.0,
    "heatingMW": 50,
    "material": "tungsten",
    "gridDemandGW": 10,
    "plantMW": 500
  },
  "result": {
    "tempKeV": 12.93,
    "tripleProduct": 38.79,
    "lawsonRatio": 1.293,
    "toyQ": 5.64,
    "fusionPowerMW": 282.0,
    "netElectricMW": 62.8,
    "material": "tungsten",
    "materialScore": 72.5,
    "materialNote": "High melting point; brittle, activation concerns.",
    "plantsForGridDemand": 20,
    "milestonesReachedToy": [
      "First plasma / integrated commissioning",
      "Burning plasma (Q~1)",
      "Net electric pilot",
      "Commercial plant on grid"
    ],
    "honestLimits": [
      "Toy Lawson/Q model; real reactors need full plasma, magnet, blanket and tritium-breeding engineering.",
      "Net-electric fusion is not yet demonstrated at grid scale; dates are scenarios, not promises.",
      "Neutron damage, tritium supply and remote maintenance may dominate cost and availability.",
      "This notebook does not design a reactor and is not energy-policy advice."
    ]
  }
}
```

Example input: `exemplo/cenario.json`

## Run it

Local only, zero dependencies. Requires Python 3.10+.

```sh
make check
./bin/ara2078 demo
./bin/ara2078 evaluate exemplo/cenario.json
./bin/ara2078 grafico assets/grafico.svg
./bin/ara2078 serve   # http://127.0.0.1:20780
./bin/ara2078 --version
```

The web UI is fully trilingual (EN/PT/ES selector, saved in localStorage, English by default).

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2078","porta":20780}`
- `GET /api/demo`
- `POST /api/evaluate` with the example JSON shape

## Tests

```sh
make check
```

unittest: core math, validation, i18n key parity, READMEs and live local API endpoints.

## Privacy

Runs only on 127.0.0.1, no external network, no CDN, no telemetry. Your inputs never leave this machine.

## Honest limits

Toy educational model only — not reactor design, energy-policy or investment advice. Net-electric fusion at grid scale is not yet demonstrated; neutron damage, tritium breeding and maintenance may dominate real cost.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
