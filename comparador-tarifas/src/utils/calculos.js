import { ALQUILER_CONTADOR_DIA, IMPUESTO_ELECTRICO, IVA } from '../data/tarifas'

const sumaPeriodos = (valores, precios) =>
  Object.keys(valores).reduce(
    (total, periodo) => total + (Number(valores[periodo]) || 0) * (precios[periodo] ?? 0),
    0,
  )

export function terminoPotencia(precioPotencia, potencias, dias) {
  // €/kW/año -> prorrateado a los días de la factura
  return sumaPeriodos(potencias, precioPotencia) * (dias / 365)
}

export function terminoEnergia(precioEnergia, consumos) {
  return sumaPeriodos(consumos, precioEnergia)
}

export function consumoTotal(consumos) {
  return Object.values(consumos).reduce((total, kwh) => total + (Number(kwh) || 0), 0)
}

export function aplicarImpuestos(subtotal) {
  const impuestoElectrico = subtotal * IMPUESTO_ELECTRICO
  const baseConIE = subtotal + impuestoElectrico
  const iva = baseConIE * IVA
  return { impuestoElectrico, iva, total: baseConIE + iva }
}

// Calcula la factura completa para una oferta comercial dada.
export function calcularFacturaOferta({ tarifa, oferta, potencias, consumos, dias }) {
  const potencia = terminoPotencia(oferta.precioPotencia, potencias, dias)
  const energia = terminoEnergia(oferta.precioEnergia, consumos)
  const feeGestion = (oferta.feeGestion ?? 0) * consumoTotal(consumos)
  const alquiler = ALQUILER_CONTADOR_DIA * dias
  const subtotal = potencia + energia + feeGestion + alquiler
  const impuestos = aplicarImpuestos(subtotal)

  return {
    potencia,
    energia,
    feeGestion,
    alquiler,
    fijo: potencia + alquiler,
    variable: energia + feeGestion,
    subtotal,
    ...impuestos,
  }
}

// Sin datos del desglose real de la factura actual (solo el importe total),
// se estima el término de potencia con precios de referencia regulados y
// se obtiene la energía por diferencia. Es una aproximación declarada como tal en la UI.
export function estimarDesgloseActual({ tarifa, potencias, dias, facturaActualTotal }) {
  const subtotalSinImpuestos =
    facturaActualTotal / (1 + IMPUESTO_ELECTRICO) / (1 + IVA)

  const potencia = terminoPotencia(tarifa.precioPotenciaReferencia, potencias, dias)
  const alquiler = ALQUILER_CONTADOR_DIA * dias
  const fijo = potencia + alquiler
  const variable = Math.max(subtotalSinImpuestos - fijo, 0)

  return { fijo, variable, subtotalSinImpuestos }
}
