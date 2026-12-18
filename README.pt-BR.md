# ARA 2078 — Caderno de Futuros da Energia de Fusão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Gire o anel do tokamak: marcos, materiais de parede e cenários de rede, sem exagero.

## O que faz

Calcula produto triplo de Lawson em modelo simples, Q, potência de fusão e elétrica líquida, índice do material de parede, usinas necessárias para uma demanda e progresso de marcos do cenário descrito.

![print](assets/print.png)

![chart](assets/grafico.svg)

## Saída real da demo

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

## Como rodar

Somente local, zero dependências. Requer Python 3.10+.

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

## Testes

```sh
make check
```

unittest: core math, validation, i18n key parity, READMEs and live local API endpoints.

## Privacidade

Roda só em 127.0.0.1, sem rede externa, sem CDN, sem telemetria. Suas entradas nunca saem desta máquina.

## Limites honestos

Modelo educacional simples — não é projeto de reator, política energética nem recomendação de investimento. Fusão com eletricidade líquida em escala de rede ainda não foi demonstrada; dano por nêutrons, produção de trítio e manutenção podem dominar o custo real.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
