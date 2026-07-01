const formatoEUR = new Intl.NumberFormat('es-ES', {
  style: 'currency',
  currency: 'EUR',
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
})

const formatoEURPreciso = new Intl.NumberFormat('es-ES', {
  style: 'currency',
  currency: 'EUR',
  minimumFractionDigits: 3,
  maximumFractionDigits: 4,
})

export const eur = (valor) => formatoEUR.format(Number.isFinite(valor) ? valor : 0)
export const eurPreciso = (valor) => formatoEURPreciso.format(Number.isFinite(valor) ? valor : 0)
