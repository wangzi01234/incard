import { api } from '../client'
import type { Tag, TagCreate, TagListResponse } from '../../types'

export const tagsApi = {
  list: async () => api.get<TagListResponse>('/api/v1/tags'),

  get: async (id: number) => api.get<Tag>(`/api/v1/tags/${id}`),

  create: async (data: TagCreate) => api.post<Tag>('/api/v1/tags', data),

  update: async (id: number, data: Partial<TagCreate>) =>
    api.put<Tag>(`/api/v1/tags/${id}`, data),

  delete: async (id: number) => api.delete(`/api/v1/tags/${id}`),
}
