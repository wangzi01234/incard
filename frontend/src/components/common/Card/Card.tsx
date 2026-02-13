import { Link } from 'react-router-dom'
import './Card.css'

export interface Tag {
  id: number
  name: string
  color: string
}

export interface Card {
  id: number
  title: string
  description: string | null
  image_url: string
  image_hash: string
  information: Record<string, unknown>
  tags: Tag[]
  created_at: string
  updated_at: string
}

interface CardProps {
  card: Card
}

export default function CardComponent({ card }: CardProps) {
  return (
    <Link to={`/cards/${card.id}`} className="card">
      <div className="card-image">
        <img src={card.image_url} alt={card.title} loading="lazy" />
      </div>
      <div className="card-content">
        <h3 className="card-title">{card.title}</h3>
        {card.description && (
          <p className="card-description">{card.description}</p>
        )}
        <div className="card-tags">
          {card.tags.map((tag) => (
            <span key={tag.id} className="card-tag">
              {tag.name}
            </span>
          ))}
        </div>
      </div>
    </Link>
  )
}
