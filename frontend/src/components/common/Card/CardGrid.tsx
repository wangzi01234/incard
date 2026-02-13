import CardComponent, { Card } from './Card'
import './CardGrid.css'

interface CardGridProps {
  cards: Card[]
  loading?: boolean
}

export default function CardGrid({ cards, loading = false }: CardGridProps) {
  if (loading) {
    return <div className="card-grid"><div className="loading">Loading cards...</div></div>
  }

  if (cards.length === 0) {
    return <div className="card-grid"><div className="card-grid-empty">No cards found</div></div>
  }

  return (
    <div className="card-grid">
      {cards.map((card) => (
        <CardComponent key={card.id} card={card} />
      ))}
    </div>
  )
}
