// Genera ofertas comerciales simuladas (Fija, Indexada, Mixta) adaptadas
// a los periodos de potencia/energía del peaje de acceso seleccionado.

const VOLATILIDAD_POR_PERIODOS = {
  2: [1.08, 0.9],
  3: [1.12, 1.0, 0.82],
  6: [1.1, 1.02, 0.95, 0.9, 0.85, 0.78],
}

const escalar = (precios, factor) =>
  Object.fromEntries(Object.entries(precios).map(([p, valor]) => [p, valor * factor]))

const conVolatilidad = (precios) => {
  const periodos = Object.keys(precios)
  const patron = VOLATILIDAD_POR_PERIODOS[periodos.length] ?? periodos.map(() => 1)
  return Object.fromEntries(periodos.map((p, i) => [p, precios[p] * patron[i]]))
}

const media = (a, b) =>
  Object.fromEntries(Object.keys(a).map((p) => [p, (a[p] + b[p]) / 2]))

export function generarOfertas(tarifa) {
  const potenciaBase = tarifa.precioPotenciaReferencia
  const energiaBase = tarifa.precioEnergiaReferencia

  const potenciaFija = escalar(potenciaBase, 0.95)
  const energiaFija = escalar(energiaBase, 0.9)

  const potenciaIndexada = escalar(potenciaBase, 0.85)
  const energiaIndexada = conVolatilidad(energiaBase)

  const potenciaMixta = escalar(potenciaBase, 0.9)
  const energiaMixta = media(energiaFija, energiaIndexada)

  return [
    {
      id: 'fija',
      tipo: 'Fija',
      comercializadora: 'EnerFija Total',
      descripcion: 'Precio cerrado 12 meses en potencia y energía. Sin sorpresas ni fee de gestión.',
      permanencia: '12 meses',
      precioPotencia: potenciaFija,
      precioEnergia: energiaFija,
      feeGestion: 0,
    },
    {
      id: 'indexada',
      tipo: 'Indexada',
      comercializadora: 'PoolWatt Directo',
      descripcion: 'Energía referenciada al precio horario del mercado mayorista + fee de gestión por kWh.',
      permanencia: 'Sin permanencia',
      precioPotencia: potenciaIndexada,
      precioEnergia: energiaIndexada,
      feeGestion: 0.015,
    },
    {
      id: 'mixta',
      tipo: 'Mixta',
      comercializadora: 'Equilibra Energía',
      descripcion: 'Potencia fija todo el año y energía semi-indexada con fee reducido.',
      permanencia: '3 meses',
      precioPotencia: potenciaMixta,
      precioEnergia: energiaMixta,
      feeGestion: 0.006,
    },
  ]
}
