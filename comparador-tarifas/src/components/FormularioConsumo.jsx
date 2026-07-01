import { Building2, CalendarRange, Factory, Gauge, Home, Receipt, Zap } from 'lucide-react'

const ICONOS_TARIFA = {
  '2.0TD': Home,
  '3.0TD': Building2,
  '6.1TD': Factory,
}

function CampoNumerico({ label, value, onChange, suffix, step = 1, min = 0 }) {
  return (
    <label className="flex flex-col gap-1">
      <span className="text-xs font-medium text-slate-500">{label}</span>
      <div className="flex items-center rounded-lg border border-slate-200 bg-white px-3 py-2 focus-within:border-emerald-400 focus-within:ring-2 focus-within:ring-emerald-100">
        <input
          type="number"
          className="w-full bg-transparent text-sm font-semibold text-slate-800 outline-none"
          value={value}
          min={min}
          step={step}
          onChange={(e) => onChange(e.target.value)}
        />
        <span className="ml-2 shrink-0 text-xs text-slate-400">{suffix}</span>
      </div>
    </label>
  )
}

export default function FormularioConsumo({
  tarifasDisponibles,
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
}) {
  const actualizarValor = (setter, estado) => (periodo, valor) =>
    setter({ ...estado, [periodo]: valor })

  const actualizarPotencia = actualizarValor(setPotencias, potencias)
  const actualizarConsumo = actualizarValor(setConsumos, consumos)

  return (
    <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
      <h2 className="text-base font-semibold text-slate-900">Tu consumo</h2>
      <p className="mt-1 text-sm text-slate-500">
        Introduce los datos de tu última factura para comparar tarifas al instante.
      </p>

      <div className="mt-5 grid grid-cols-3 gap-2">
        {tarifasDisponibles.map((t) => {
          const Icono = ICONOS_TARIFA[t.id]
          const activa = t.id === tarifaId
          return (
            <button
              key={t.id}
              type="button"
              onClick={() => setTarifaId(t.id)}
              className={`flex flex-col items-center gap-1.5 rounded-xl border px-3 py-3 text-center transition ${
                activa
                  ? 'border-emerald-500 bg-emerald-50 text-emerald-700'
                  : 'border-slate-200 text-slate-500 hover:border-slate-300 hover:bg-slate-50'
              }`}
            >
              <Icono className="h-5 w-5" strokeWidth={2} />
              <span className="text-sm font-semibold">{t.nombre}</span>
              <span className="text-[11px] leading-tight text-slate-400">{t.segmento}</span>
            </button>
          )
        })}
      </div>
      <p className="mt-2 text-xs text-slate-400">{tarifa.descripcion}</p>

      <div className="mt-6">
        <div className="mb-2 flex items-center gap-1.5 text-sm font-semibold text-slate-700">
          <Gauge className="h-4 w-4 text-emerald-600" />
          Potencia contratada
        </div>
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3">
          {tarifa.periodosPotencia.map((p) => (
            <CampoNumerico
              key={p}
              label={tarifa.etiquetasPotencia[p]}
              suffix="kW"
              step={0.1}
              value={potencias[p] ?? ''}
              onChange={(valor) => actualizarPotencia(p, valor)}
            />
          ))}
        </div>
      </div>

      <div className="mt-6">
        <div className="mb-2 flex items-center gap-1.5 text-sm font-semibold text-slate-700">
          <Zap className="h-4 w-4 text-amber-500" />
          Consumo por periodo
        </div>
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3">
          {tarifa.periodosEnergia.map((p) => (
            <CampoNumerico
              key={p}
              label={tarifa.etiquetas[p]}
              suffix="kWh"
              value={consumos[p] ?? ''}
              onChange={(valor) => actualizarConsumo(p, valor)}
            />
          ))}
        </div>
      </div>

      <div className="mt-6 grid grid-cols-2 gap-3">
        <CampoNumerico
          label="Días de facturación"
          suffix="días"
          value={diasFactura}
          onChange={setDiasFactura}
        />
        <label className="flex flex-col gap-1">
          <span className="flex items-center gap-1 text-xs font-medium text-slate-500">
            <Receipt className="h-3.5 w-3.5" />
            Coste factura actual
          </span>
          <div className="flex items-center rounded-lg border border-slate-200 bg-white px-3 py-2 focus-within:border-emerald-400 focus-within:ring-2 focus-within:ring-emerald-100">
            <input
              type="number"
              className="w-full bg-transparent text-sm font-semibold text-slate-800 outline-none"
              value={facturaActual}
              min={0}
              step={1}
              onChange={(e) => setFacturaActual(e.target.value)}
            />
            <span className="ml-2 shrink-0 text-xs text-slate-400">€</span>
          </div>
        </label>
      </div>

      <div className="mt-4 flex items-start gap-2 rounded-lg bg-slate-50 p-3 text-xs text-slate-500">
        <CalendarRange className="mt-0.5 h-3.5 w-3.5 shrink-0" />
        <p>
          Periodos horarios de {tarifa.nombre}: {tarifa.periodosEnergia.map((p) => tarifa.etiquetas[p]).join(', ')}.
          Consulta los horarios exactos de tu distribuidora.
        </p>
      </div>
    </section>
  )
}
