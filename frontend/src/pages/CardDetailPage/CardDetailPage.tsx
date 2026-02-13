import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { cardsApi } from '@/api'
import type { Card } from '@/types'
import './CardDetailPage.css'

export default function CardDetailPage() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const [card, setCard] = useState<Card | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    async function loadCard() {
      if (!id) return
      try {
        setLoading(true)
        setError(null)
        const data = await cardsApi.get(Number(id))
        setCard(data)
      } catch (err) {
        setError('Card not found')
        console.error('Failed to load card:', err)
      } finally {
        setLoading(false)
      }
    }
    loadCard()
  }, [id])

  if (loading) {
    return <div className="loading">Loading card...</div>
  }

  if (error || !card) {
    return <div className="error">{error || 'Card not found'}</div>
  }

  return (
    <div className="card-detail">
      <button className="back-link" onClick={() => navigate(-1)}>
        ← Back
      </button>

      <div className="detail-content">
        <div className="detail-image">
          <img src={card.image_url} alt={card.title} />
        </div>

        <div className="detail-body">
          <div className="detail-header">
            <h1 className="detail-title">{card.title}</h1>
            {card.description && (
              <p className="detail-description">{card.description}</p>
            )}
          </div>

          <div className="detail-tags">
            {card.tags.map((tag) => (
              <span key={tag.id} className="detail-tag" style={{ borderColor: tag.color }}>
                {tag.name}
              </span>
            ))}
          </div>

          {Object.keys(card.information).length > 0 && (
            <div className="detail-section">
              <h2 className="detail-section-title">Information</h2>
              <div className="detail-info-list">
                {Object.entries(card.information).map(([key, value]) => (
                  <div key={key} className="detail-info-item">
                    <div className="detail-info-label">{key}</div>
                    <div className="detail-info-value">
                      {String(value)}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
