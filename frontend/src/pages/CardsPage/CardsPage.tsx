import { useEffect, useState } from 'react'
import Button from '@/components/common/Button/Button'
import CardGrid from '@/components/common/Card/CardGrid'
import { cardsApi, tagsApi } from '@/api'
import type { Card, TagListResponse } from '@/types'
import './CardsPage.css'

export default function CardsPage() {
  const [cards, setCards] = useState<Card[]>([])
  const [tags, setTags] = useState<TagListResponse['tags']>([])
  const [total, setTotal] = useState(0)
  const [page, setPage] = useState(1)
  const [pageSize] = useState(20)
  const [selectedTag, setSelectedTag] = useState<number | undefined>(undefined)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true)
        const [cardsResponse, tagsResponse] = await Promise.all([
          cardsApi.list({ tag_id: selectedTag, page, page_size: pageSize }),
          tagsApi.list(),
        ])
        setCards(cardsResponse.cards)
        setTotal(cardsResponse.total)
        setTags(tagsResponse.tags)
      } catch (error) {
        console.error('Failed to load data:', error)
      } finally {
        setLoading(false)
      }
    }
    loadData()
  }, [page, pageSize, selectedTag])

  const totalPages = Math.ceil(total / pageSize)

  return (
    <div className="cards-page">
      <div className="page-header">
        <h1 className="page-title">Cards</h1>
        <Button variant="primary">+ New Card</Button>
      </div>

      <div className="filter-bar">
        <select
          className="filter-select"
          value={selectedTag || ''}
          onChange={(e) => {
            setSelectedTag(e.target.value ? Number(e.target.value) : undefined)
            setPage(1)
          }}
        >
          <option value="">All Tags</option>
          {tags.map((tag) => (
            <option key={tag.id} value={tag.id}>
              {tag.name} ({tag.card_count})
            </option>
          ))}
        </select>
      </div>

      <CardGrid cards={cards} loading={loading} />

      {totalPages > 1 && (
        <div className="pagination">
          <button
            className="pagination-button"
            disabled={page === 1}
            onClick={() => setPage(page - 1)}
          >
            Previous
          </button>
          <span className="pagination-info">
            Page {page} of {totalPages} ({total} total)
          </span>
          <button
            className="pagination-button"
            disabled={page === totalPages}
            onClick={() => setPage(page + 1)}
          >
            Next
          </button>
        </div>
      )}
    </div>
  )
}
