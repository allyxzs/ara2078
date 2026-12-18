# ARA 2078 — Cuaderno de Futuros de la Energía de Fusión

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Gira el anillo del tokamak: hitos, materiales de pared y escenarios de red, sin exageración.

## Qué hace

Calcula el producto triple de Lawson en un modelo simple, Q, potencia de fusión y eléctrica neta, índice del material de pared, plantas necesarias para una demanda y progreso de hitos del escenario descrito.

![print](assets/print.png)

![chart](assets/grafico.svg)

## Salida real de la demo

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

## Cómo ejecutarlo

Solo local, cero dependencias. Requiere Python 3.10+.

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

## Pruebas

```sh
make check
```

unittest: core math, validation, i18n key parity, READMEs and live local API endpoints.

## Privacidad

Se ejecuta solo en 127.0.0.1, sin red externa, sin CDN, sin telemetría. Tus datos nunca salen de esta máquina.

## Límites honestos

Modelo educativo simple — no es diseño de reactor, política energética ni asesoría de inversión. La fusión con electricidad neta a escala de red aún no se ha demostrado; el daño por neutrones, la producción de tritio y el mantenimiento pueden dominar el costo real.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
