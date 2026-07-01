import { Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { CalendarCheck, Gauge, PiggyBank, Zap } from 'lucide-react'
import { eur } from '../utils/formato'

function Metrica({ icono: Icono, etiqueta, valor, tono }) {
  return (
    <div className="flex flex-1 items-center gap-3 rounded-xl bg-white/10 p-4">
      <div className="rounded-lg bg-white/15 p-2">
        <Icono className="h-5 w-5" />
      </div>
      <div>
        <p className="text-xs text-emerald-50/80">{etiqueta}</p>
        <p className={`text-xl font-bold ${tono}`}>{valor}</p>
      </div>
    </div>
  )
}

export default function DashboardAhorro({ ahorro, mejor, estimacionActual, facturaActual }) {
  if (!ahorro || !mejor) return null

  const datosGrafico = [
    {
      nombre: 'Factura actual',
      Potencia: Number(estimacionActual.fijo.toFixed(2)),
      Energía: Number(estimacionActual.variable.toFixed(2)),
    },
    {
      nombre: mejor.oferta.comercializadora,
      Potencia: Number(mejor.calculo.fijo.toFixed(2)),
      Energía: Number(mejor.calculo.variable.toFixed(2)),
    },
  ]

  return (
    <section className="rounded-2xl bg-gradient-to-br from-emerald-600 to-teal-700 p-6 text-white shadow-lg">
      <div className="flex items-center gap-2">
        <PiggyBank className="h-5 w-5" />
        <h2 className="text-base font-semibold">Ahorro estimado con {mejor.oferta.comercializadora}</h2>
      </div>

      <div className="mt-4 flex flex-col gap-3 sm:flex-row">
        <Metrica
          icono={CalendarCheck}
          etiqueta="Ahorro mensual"
          valor={eur(ahorro.mensual)}
          tono={ahorro.mensual >= 0 ? 'text-white' : 'text-rose-200'}
        />
        <Metrica
          icono={PiggyBank}
          etiqueta="Ahorro anual estimado"
          valor={eur(ahorro.anual)}
          tono={ahorro.anual >= 0 ? 'text-white' : 'text-rose-200'}
        />
      </div>

      <div className="mt-5 grid grid-cols-1 gap-4 lg:grid-cols-2">
        <div className="rounded-xl bg-white p-4 text-slate-800">
          <p className="mb-2 text-xs font-semibold uppercase tracking-wide text-slate-400">
            Desglose del ahorro
          </p>
          <div className="space-y-3">
            <div className="flex items-center justify-between gap-3">
              <span className="flex min-w-0 items-center gap-1.5 text-sm text-slate-600">
                <Gauge className="h-4 w-4 shrink-0 text-sky-600" /> Fijo (potencia)
              </span>
              <span
                className={`shrink-0 text-sm font-semibold ${ahorro.fijo >= 0 ? 'text-emerald-600' : 'text-rose-500'}`}
              >
                {eur(ahorro.fijo)}
              </span>
            </div>
            <div className="flex items-center justify-between gap-3">
              <span className="flex min-w-0 items-center gap-1.5 text-sm text-slate-600">
                <Zap className="h-4 w-4 shrink-0 text-amber-500" /> Variable (energía)
              </span>
              <span
                className={`shrink-0 text-sm font-semibold ${ahorro.variable >= 0 ? 'text-emerald-600' : 'text-rose-500'}`}
              >
                {eur(ahorro.variable)}
              </span>
            </div>
          </div>
          <p className="mt-3 text-[11px] leading-snug text-slate-400">
            El término fijo actual se estima con precios de potencia de referencia; la energía se
            calcula por diferencia con el importe de tu factura. Es una aproximación orientativa.
          </p>
        </div>

        <div className="rounded-xl bg-white p-3 text-slate-800">
          <p className="mb-2 pl-1 text-xs font-semibold uppercase tracking-wide text-slate-400">
            Comparativa de coste
          </p>
          <ResponsiveContainer width="100%" height={180}>
            <BarChart data={datosGrafico} margin={{ top: 4, right: 8, left: -16, bottom: 0 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" vertical={false} />
              <XAxis dataKey="nombre" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip formatter={(valor) => eur(valor)} />
              <Legend wrapperStyle={{ fontSize: 11 }} />
              <Bar dataKey="Potencia" stackId="coste" fill="#0284c7" radius={[4, 4, 0, 0]} />
              <Bar dataKey="Energía" stackId="coste" fill="#f59e0b" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </section>
  )
}
