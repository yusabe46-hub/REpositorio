import { Tags } from 'lucide-react'
import OfertaCard from './OfertaCard'

export default function ListaOfertas({ resultados, facturaActual }) {
  return (
    <section>
      <div className="mb-4 flex items-center gap-2">
        <Tags className="h-5 w-5 text-emerald-600" />
        <h2 className="text-base font-semibold text-slate-900">Ofertas de mercado</h2>
      </div>
      <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
        {resultados.map(({ oferta, calculo }, index) => (
          <OfertaCard
            key={oferta.id}
            oferta={oferta}
            calculo={calculo}
            facturaActual={facturaActual}
            esMejor={index === 0}
          />
        ))}
      </div>
    </section>
  )
}
