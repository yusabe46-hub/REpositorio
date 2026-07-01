// Modelo de peajes de acceso del mercado eléctrico español.
// Los precios de referencia son valores orientativos para simulación,
// no proceden de BOE/CNMC en tiempo real.

export const IMPUESTO_ELECTRICO = 0.0511269632 // IE sobre potencia + energía + alquiler
export const IVA = 0.21 // IVA general vigente sobre la base con impuesto eléctrico
export const ALQUILER_CONTADOR_DIA = 0.026 // €/día, equipo de medida estándar

export const TARIFAS = {
  '2.0TD': {
    id: '2.0TD',
    nombre: '2.0TD',
    descripcion: 'Hogares y pequeños negocios (potencia ≤ 15 kW)',
    segmento: 'Residencial',
    periodosPotencia: ['P1', 'P2'],
    periodosEnergia: ['P1', 'P2', 'P3'],
    etiquetas: {
      P1: 'Punta',
      P2: 'Llano',
      P3: 'Valle',
    },
    etiquetasPotencia: {
      P1: 'Punta',
      P2: 'Valle',
    },
    horarios: {
      P1: 'Laborables 10-14h y 18-22h',
      P2: 'Laborables 8-10h, 14-18h y 22-24h',
      P3: 'Noches, fines de semana y festivos',
    },
    // €/kW y año
    precioPotenciaReferencia: { P1: 30.67, P2: 1.42 },
    // €/kWh
    precioEnergiaReferencia: { P1: 0.1856, P2: 0.1456, P3: 0.0798 },
    potenciaDefault: { P1: 4.6, P2: 4.6 },
    consumoDefault: { P1: 90, P2: 130, P3: 130 },
    facturaActualDefault: 90,
  },
  '3.0TD': {
    id: '3.0TD',
    nombre: '3.0TD',
    descripcion: 'Pymes y comercios en baja tensión (potencia > 15 kW)',
    segmento: 'Pymes',
    periodosPotencia: ['P1', 'P2', 'P3', 'P4', 'P5', 'P6'],
    periodosEnergia: ['P1', 'P2', 'P3', 'P4', 'P5', 'P6'],
    etiquetas: {
      P1: 'P1 (punta)',
      P2: 'P2',
      P3: 'P3',
      P4: 'P4',
      P5: 'P5',
      P6: 'P6 (valle)',
    },
    etiquetasPotencia: {
      P1: 'P1 (punta)',
      P2: 'P2',
      P3: 'P3',
      P4: 'P4',
      P5: 'P5',
      P6: 'P6 (valle)',
    },
    horarios: {
      P1: 'Horas punta de invierno/verano',
      P2: 'Horas altas',
      P3: 'Horas medias-altas',
      P4: 'Horas medias',
      P5: 'Horas bajas',
      P6: 'Fines de semana y madrugadas',
    },
    precioPotenciaReferencia: { P1: 22, P2: 19, P3: 15, P4: 11, P5: 7, P6: 3 },
    precioEnergiaReferencia: {
      P1: 0.17,
      P2: 0.155,
      P3: 0.14,
      P4: 0.125,
      P5: 0.105,
      P6: 0.085,
    },
    potenciaDefault: { P1: 40, P2: 40, P3: 40, P4: 40, P5: 40, P6: 40 },
    consumoDefault: { P1: 800, P2: 700, P3: 900, P4: 600, P5: 500, P6: 400 },
    facturaActualDefault: 950,
  },
  '6.1TD': {
    id: '6.1TD',
    nombre: '6.1TD',
    descripcion: 'Consumidores industriales en alta tensión (1 kV - 30 kV)',
    segmento: 'Industrial',
    periodosPotencia: ['P1', 'P2', 'P3', 'P4', 'P5', 'P6'],
    periodosEnergia: ['P1', 'P2', 'P3', 'P4', 'P5', 'P6'],
    etiquetas: {
      P1: 'P1 (punta)',
      P2: 'P2',
      P3: 'P3',
      P4: 'P4',
      P5: 'P5',
      P6: 'P6 (valle)',
    },
    etiquetasPotencia: {
      P1: 'P1 (punta)',
      P2: 'P2',
      P3: 'P3',
      P4: 'P4',
      P5: 'P5',
      P6: 'P6 (valle)',
    },
    horarios: {
      P1: 'Horas punta de invierno/verano',
      P2: 'Horas altas',
      P3: 'Horas medias-altas',
      P4: 'Horas medias',
      P5: 'Horas bajas',
      P6: 'Fines de semana y madrugadas',
    },
    precioPotenciaReferencia: { P1: 14, P2: 12, P3: 9, P4: 7, P5: 5, P6: 2 },
    precioEnergiaReferencia: {
      P1: 0.135,
      P2: 0.125,
      P3: 0.115,
      P4: 0.105,
      P5: 0.095,
      P6: 0.08,
    },
    potenciaDefault: { P1: 250, P2: 250, P3: 250, P4: 250, P5: 250, P6: 250 },
    consumoDefault: {
      P1: 6000,
      P2: 5000,
      P3: 7000,
      P4: 4500,
      P5: 4000,
      P6: 3500,
    },
    facturaActualDefault: 9800,
  },
}

export const LISTA_TARIFAS = Object.values(TARIFAS)

export function getTarifa(id) {
  return TARIFAS[id] ?? TARIFAS['2.0TD']
}
