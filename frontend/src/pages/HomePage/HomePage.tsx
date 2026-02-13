import { useEffect, useState } from 'react'
import { cardsApi, tagsApi } from '@/api'
import './HomePage.css'

export default function HomePage() {
  const [stats, setStats] = useState({ cardCount: 0, tagCount: 0 })
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function loadStats() {
      try {
        const [cardsResponse, tagsResponse] = await Promise.all([
          cardsApi.list({ page_size: 1 }),
          tagsApi.list(),
        ])
        setStats({
          cardCount: cardsResponse.total,
          tagCount: tagsResponse.total,
        })
      } catch (error) {
        console.error('Failed to load stats:', error)
      } finally {
        setLoading(false)
      }
    }
    loadStats()
  }, [])

  return (
    <div className="home">
      <section className="hero">
        <h1>InCard</h1>
        <p>Everything in Card — A card-based object storage and display system</p>
        <div className="hero-stats">
          <div className="stat-item">
            <div className="stat-value">{loading ? '...' : stats.cardCount}</div>
            <div className="stat-label">Cards</div>
          </div>
          <div className="stat-item">
            <div className="stat-value">{loading ? '...' : stats.tagCount}</div>
            <div className="stat-label">Tags</div>
          </div>
        </div>
      </section>

      <section className="features">
        <div className="feature-card">
          <h3>Card-Based Storage</h3>
          <p>Store any object as a card with an image, information, and tags.</p>
        </div>
        <div className="feature-card">
          <h3>Flexible Tagging</h3>
          <p>Categorize cards with tags that define their information schema.</p>
        </div>
        <div className="feature-card">
          <h3>Beautiful Design</h3>
          <p>A minimalist black & white ink style, game-inspired UI.</p>
        </div>
      </section>
    </div>
  )
}
