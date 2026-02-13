import { api } from '../client'
import type { Card, CardCreate, CardListResponse } from '../../types'

export const cardsApi = {
  list: async (params: { tag_id?: number; page?: number; page_size?: number } = {}) => {
    const searchParams = new URLSearchParams()
    if (params.tag_id) searchParams.append('tag_id', params.tag_id.toString())
    if (params.page) searchParams.append('page', params.page.toString())
    if (params.page_size) searchParams.append('page_size', params.page_size.toString())

    const query = searchParams.toString()
    return api.get<CardListResponse>(`/api/v1/cards${query ? `?${query}` : ''}`)
  },

  get: async (id: number) => api.get<Card>(`/api/v1/cards/${id}`),

  create: async (data: CardCreate) => api.post<Card>('/api/v1/cards', data),

  update: async (id: number, data: Partial<CardCreate>) =>
    api.put<Card>(`/api/v1/cards/${id}`, data),

  delete: async (id: number) => api.delete(`/api/v1/cards/${id}`),
}
