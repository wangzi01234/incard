import { useEffect, useState } from 'react'
import Button from '@/components/common/Button/Button'
import { tagsApi } from '@/api'
import type { TagListResponse } from '@/types'
import './TagsPage.css'

export default function TagsPage() {
  const [tags, setTags] = useState<TagListResponse['tags']>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function loadTags() {
      try {
        setLoading(true)
        const data = await tagsApi.list()
        setTags(data.tags)
      } catch (error) {
        console.error('Failed to load tags:', error)
      } finally {
        setLoading(false)
      }
    }
    loadTags()
  }, [])

  return (
    <div className="tags-page">
      <div className="page-header">
        <h1 className="page-title">Tags</h1>
        <Button variant="primary">+ New Tag</Button>
      </div>

      {loading ? (
        <div className="loading">Loading tags...</div>
      ) : tags.length === 0 ? (
        <div className="empty">No tags found</div>
      ) : (
        <div className="tags-grid">
          {tags.map((tag) => (
            <div key={tag.id} className="tag-card">
              <h3 className="tag-name">{tag.name}</h3>
              {tag.description && (
                <p className="tag-description">{tag.description}</p>
              )}
              <p className="tag-count">{tag.card_count} cards</p>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
