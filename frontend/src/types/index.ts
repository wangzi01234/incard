import { Card as CardComponent } from '../components/common/Card/index'

export type Card = CardComponent

export interface Tag {
  id: number
  name: string
  color: string
  description: string | null
  schema: Record<string, unknown>
  card_count: number
  created_at: string
  updated_at: string
}

export interface CardListResponse {
  cards: Card[]
  total: number
  page: number
  page_size: number
}

export interface TagListResponse {
  tags: Tag[]
  total: number
}

export interface CardCreate {
  title: string
  description: string | null
  information: Record<string, unknown>
  tag_ids: number[]
  image_data: string
}

export interface TagCreate {
  name: string
  color: string
  description: string | null
  schema: Record<string, unknown>
}
