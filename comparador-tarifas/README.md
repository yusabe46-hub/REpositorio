# Comparador Avanzado de Tarifas de Luz

Comparador interactivo de tarifas del mercado eléctrico español (2.0TD, 3.0TD y 6.1TD),
construido con React + Vite y Tailwind CSS.

## Funcionalidad

- Selector de tarifa que adapta dinámicamente los periodos de potencia/energía:
  2 periodos de potencia / 3 de energía en 2.0TD, 6/6 en 3.0TD y 6.1TD.
- Simulación de 3 tipos de oferta comercial (Fija, Indexada con fee de gestión,
  Mixta) calculadas en tiempo real con término de potencia, término de energía,
  impuesto eléctrico e IVA.
- Dashboard de ahorro mensual/anual con desglose entre término fijo (potencia)
  y variable (energía) frente a la factura actual introducida por el usuario.

Los precios de peajes y ofertas (`src/data/tarifas.js`, `src/data/ofertas.js`)
son valores de referencia orientativos para la simulación, no proceden de
tarifas oficiales en tiempo real.

## Desarrollo

```bash
npm install
npm run dev
```

## Build de producción

```bash
npm run build
```
