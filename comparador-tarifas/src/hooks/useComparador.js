import { useEffect, useMemo, useState } from 'react'
import { getTarifa } from '../data/tarifas'
import { generarOfertas } from '../data/ofertas'
import { calcularFacturaOferta, estimarDesgloseActual } from '../utils/calculos'

export function useComparador() {
  const [tarifaId, setTarifaId] = useState('2.0TD')
  const tarifa = useMemo(() => getTarifa(tarifaId), [tarifaId])

  const [potencias, setPotencias] = useState(tarifa.potenciaDefault)
  const [consumos, setConsumos] = useState(tarifa.consumoDefault)
  const [diasFactura, setDiasFactura] = useState(30)
  const [facturaActual, setFacturaActual] = useState(tarifa.facturaActualDefault)

  // Al cambiar de tarifa, los periodos disponibles cambian (2/3 vs 6)
  // y la escala de consumo es muy distinta, así que se reinician los
  // valores a los por defecto de la nueva tarifa.
  useEffect(() => {
    setPotencias(tarifa.potenciaDefault)
    setConsumos(tarifa.consumoDefault)
    setFacturaActual(tarifa.facturaActualDefault)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tarifaId])

  const ofertas = useMemo(() => generarOfertas(tarifa), [tarifa])

  const resultados = useMemo(
    () =>
      ofertas
        .map((oferta) => ({
          oferta,
          calculo: calcularFacturaOferta({ tarifa, oferta, potencias, consumos, dias: diasFactura }),
        }))
        .sort((a, b) => a.calculo.total - b.calculo.total),
    [ofertas, tarifa, potencias, consumos, diasFactura],
  )

  const mejor = resultados[0]

  const estimacionActual = useMemo(
    () =>
      estimarDesgloseActual({
        tarifa,
        potencias,
        dias: diasFactura,
        facturaActualTotal: Number(facturaActual) || 0,
      }),
    [tarifa, potencias, diasFactura, facturaActual],
  )

  const ahorro = useMemo(() => {
    if (!mejor) return null
    const mensual = (Number(facturaActual) || 0) - mejor.calculo.total
    const anual = mensual * (365 / diasFactura)
    const fijo = estimacionActual.fijo - mejor.calculo.fijo
    const variable = estimacionActual.variable - mejor.calculo.variable
    return { mensual, anual, fijo, variable }
  }, [mejor, facturaActual, diasFactura, estimacionActual])

  return {
    tarifaId,
    setTarifaId,
    tarifa,
    potencias,
    setPotencias,
    consumos,
    setConsumos,
    diasFactura,
    setDiasFactura,
    facturaActual,
    setFacturaActual,
    resultados,
    mejor,
    estimacionActual,
    ahorro,
  }
}
