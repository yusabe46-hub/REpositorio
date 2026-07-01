import { Zap } from 'lucide-react'
import FormularioConsumo from './components/FormularioConsumo'
import ListaOfertas from './components/ListaOfertas'
import DashboardAhorro from './components/DashboardAhorro'
import { useComparador } from './hooks/useComparador'
import { LISTA_TARIFAS } from './data/tarifas'

function App() {
  const {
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
  } = useComparador()

  return (
    <div className="min-h-svh bg-slate-50">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-6xl items-center gap-2 px-4 py-4 sm:px-6">
          <div className="rounded-lg bg-emerald-600 p-2">
            <Zap className="h-5 w-5 text-white" fill="currentColor" />
          </div>
          <div>
            <h1 className="text-lg font-bold text-slate-900">Comparador Avanzado de Tarifas de Luz</h1>
            <p className="text-xs text-slate-500">Mercado eléctrico español · 2.0TD · 3.0TD · 6.1TD</p>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-[380px_1fr]">
          <FormularioConsumo
            tarifasDisponibles={LISTA_TARIFAS}
            tarifaId={tarifaId}
            setTarifaId={setTarifaId}
            tarifa={tarifa}
            potencias={potencias}
            setPotencias={setPotencias}
            consumos={consumos}
            setConsumos={setConsumos}
            diasFactura={diasFactura}
            setDiasFactura={setDiasFactura}
            facturaActual={facturaActual}
            setFacturaActual={setFacturaActual}
          />

          <div className="flex flex-col gap-6">
            <DashboardAhorro
              ahorro={ahorro}
              mejor={mejor}
              estimacionActual={estimacionActual}
              facturaActual={facturaActual}
            />
            <ListaOfertas resultados={resultados} facturaActual={facturaActual} />
          </div>
        </div>

        <p className="mt-10 text-center text-xs text-slate-400">
          Simulación con fines informativos. Los precios de peajes y ofertas son valores de
          referencia orientativos, no proceden de tarifas oficiales en tiempo real.
        </p>
      </main>
    </div>
  )
}

export default App
