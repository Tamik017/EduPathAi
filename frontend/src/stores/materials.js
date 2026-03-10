import { defineStore } from 'pinia'
import api from '../services/api'

export const useMaterialsStore = defineStore('materials', {
  state: () => ({
    materials: [],
    recommendations: [],
    currentMaterial: null,
    tags: [],
    loading: false,
    filters: {
      contentType: null,
      difficulty: null,
      tag: null,
      search: '',
    },
  }),

  getters: {
    filteredMaterials: (state) => {
      let filtered = [...state.materials]
      
      if (state.filters.contentType) {
        filtered = filtered.filter(m => m.content_type === state.filters.contentType)
      }
      if (state.filters.difficulty) {
        filtered = filtered.filter(m => m.difficulty_level === state.filters.difficulty)
      }
      if (state.filters.tag) {
        filtered = filtered.filter(m => 
          m.tags.some(t => t.name === state.filters.tag)
        )
      }
      if (state.filters.search) {
        const search = state.filters.search.toLowerCase()
        filtered = filtered.filter(m => 
          m.title.toLowerCase().includes(search) ||
          m.description?.toLowerCase().includes(search) ||
          m.author?.toLowerCase().includes(search)
        )
      }
      
      return filtered
    },
  },

  actions: {
    async fetchMaterials() {
      this.loading = true
      try {
        const params = {}
        if (this.filters.contentType) params.content_type = this.filters.contentType
        if (this.filters.difficulty) params.difficulty = this.filters.difficulty
        if (this.filters.tag) params.tag = this.filters.tag
        if (this.filters.search) params.search = this.filters.search
        
        const response = await api.get('/materials/', { params })
        this.materials = response.data
      } catch (error) {
        console.error('Error fetching materials:', error)
      } finally {
        this.loading = false
      }
    },

    async fetchRecommendations() {
      this.loading = true
      try {
        const response = await api.get('/materials/recommendations/')
        this.recommendations = response.data
      } catch (error) {
        console.error('Error fetching recommendations:', error)
      } finally {
        this.loading = false
      }
    },

    async fetchMaterial(id) {
      this.loading = true
      try {
        const response = await api.get(`/materials/${id}`)
        this.currentMaterial = response.data
      } catch (error) {
        console.error('Error fetching material:', error)
      } finally {
        this.loading = false
      }
    },

    async fetchTags() {
      try {
        const response = await api.get('/users/available-tags')
        this.tags = response.data
      } catch (error) {
        console.error('Error fetching tags:', error)
      }
    },

    setFilter(filter, value) {
      this.filters[filter] = value
      this.fetchMaterials()
    },

    resetFilters() {
      this.filters = {
        contentType: null,
        difficulty: null,
        tag: null,
        search: '',
      }
      this.fetchMaterials()
    },
  },
})