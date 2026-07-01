import { Crown, Lock, Shuffle, TrendingDown, TrendingUp } from 'lucide-react'
import { eur, eurPreciso } from '../utils/formato'

const ICONOS_TIPO = {
  Fija: Lock,
  Indexada: TrendingUp,
  Mixta: Shuffle,
}

const COLOR_TIPO = {
  Fija: 'bg-sky-50 text-sky-700 border-sky-200',
  Indexada: 'bg-amber-50 text-amber-700 border-amber-200',
  Mixta: 'bg-violet-50 text-violet-700 border-violet-200',
}

export default function OfertaCard({ oferta, calculo, facturaActual, esMejor }) {
  const Icono = ICONOS_TIPO[oferta.tipo] ?? Lock
  const ahorro = (Number(facturaActual) || 0) - calculo.total
  const ahorra = ahorro > 0

  return (
    <article
      className={`relative flex flex-col gap-4 rounded-2xl border bg-white p-5 shadow-sm transition hover:shadow-md ${
        esMejor ? 'border-emerald-400 ring-2 ring-emerald-100' : 'border-slate-200'
      }`}
    >
      {esMejor && (
        <span className="absolute -top-3 left-5 flex items-center gap-1 rounded-full bg-emerald-500 px-3 py-1 text-xs font-semibold text-white shadow">
          <Crown className="h-3.5 w-3.5" /> Mejor oferta
        </span>
      )}

      <div className="flex items-start justify-between">
        <div>
          <p className="text-sm font-semibold text-slate-900">{oferta.comercializadora}</p>
          <span
            className={`mt-1 inline-flex items-center gap-1 rounded-full border px-2 py-0.5 text-[11px] font-medium ${COLOR_TIPO[oferta.tipo]}`}
          >
            <Icono className="h-3 w-3" />
            {oferta.tipo}
          </span>
        </div>
        <span className="text-[11px] text-slate-400">{oferta.permanencia}</span>
      </div>

      <p className="text-xs text-slate-500">{oferta.descripcion}</p>

      <div className="flex items-end justify-between border-t border-slate-100 pt-4">
        <div>
          <p className="text-[11px] uppercase tracking-wide text-slate-400">Total estimado</p>
          <p className="text-2xl font-bold text-slate-900">{eur(calculo.total)}</p>
        </div>
        <div className={`flex items-center gap-1 text-sm font-semibold ${ahorra ? 'text-emerald-600' : 'text-rose-500'}`}>
          {ahorra ? <TrendingDown className="h-4 w-4" /> : <TrendingUp className="h-4 w-4" />}
          {eur(Math.abs(ahorro))} {ahorra ? 'ahorro' : 'más caro'}
        </div>
      </div>

      <dl className="grid grid-cols-2 gap-x-4 gap-y-1.5 rounded-lg bg-slate-50 p-3 text-xs">
        <dt className="text-slate-500">Término potencia</dt>
        <dd className="text-right font-medium text-slate-700">{eur(calculo.potencia)}</dd>
        <dt className="text-slate-500">Término energía</dt>
        <dd className="text-right font-medium text-slate-700">{eur(calculo.energia)}</dd>
        {calculo.feeGestion > 0 && (
          <>
            <dt className="text-slate-500">Fee de gestión</dt>
            <dd className="text-right font-medium text-slate-700">{eur(calculo.feeGestion)}</dd>
          </>
        )}
        <dt className="text-slate-500">Impuesto eléctrico</dt>
        <dd className="text-right font-medium text-slate-700">{eur(calculo.impuestoElectrico)}</dd>
        <dt className="text-slate-500">IVA (21%)</dt>
        <dd className="text-right font-medium text-slate-700">{eur(calculo.iva)}</dd>
      </dl>

      {oferta.feeGestion > 0 && (
        <p className="text-[11px] text-slate-400">
          Fee de gestión: {eurPreciso(oferta.feeGestion)}/kWh sobre el consumo total.
        </p>
      )}
    </article>
  )
}
