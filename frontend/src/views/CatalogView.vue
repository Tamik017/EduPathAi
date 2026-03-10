<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold text-gray-900 mb-8">Каталог материалов</h1>

    <div class="flex flex-col lg:flex-row gap-8">
      <!-- Боковая панель с фильтрами -->
      <div class="lg:w-64 space-y-6">
        <div class="bg-white rounded-lg shadow p-4">
          <h3 class="font-semibold mb-3">Фильтры</h3>
          
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Тип контента</label>
              <select v-model="filters.contentType" @change="applyFilters" 
                      class="w-full p-2 border border-gray-300 rounded-md text-sm">
                <option value="">Все типы</option>
                <option value="course">Курсы</option>
                <option value="article">Статьи</option>
                <option value="video">Видео</option>
              </select>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Сложность</label>
              <select v-model="filters.difficulty" @change="applyFilters"
                      class="w-full p-2 border border-gray-300 rounded-md text-sm">
                <option value="">Любая</option>
                <option value="beginner">Начальный</option>
                <option value="intermediate">Средний</option>
                <option value="advanced">Продвинутый</option>
              </select>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Поиск</label>
              <input type="text" v-model="filters.search" @input="debouncedSearch"
                     placeholder="Поиск по названию..."
                     class="w-full p-2 border border-gray-300 rounded-md text-sm">
            </div>

            <button @click="resetFilters" 
                    class="w-full btn-secondary text-sm">
              Сбросить фильтры
            </button>
          </div>
        </div>

        <div class="bg-white rounded-lg shadow p-4">
          <h3 class="font-semibold mb-3">Популярные теги</h3>
          <div class="flex flex-wrap gap-2">
            <button v-for="tag in popularTags" :key="tag.id"
                    @click="filters.tag = tag.name; applyFilters()"
                    :class="[
                      'px-2 py-1 rounded-full text-xs transition-colors',
                      filters.tag === tag.name 
                        ? 'bg-primary-600 text-white' 
                        : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                    ]">
              {{ tag.name }}
            </button>
          </div>
        </div>
      </div>

      <!-- Список материалов -->
      <div class="flex-1">
        <div class="mb-4 flex justify-between items-center">
          <p class="text-gray-600">
            Найдено материалов: {{ materialsStore.filteredMaterials.length }}
          </p>
          <div class="flex items-center space-x-2">
            <span class="text-sm text-gray-600">Сортировка:</span>
            <select v-model="sortBy" class="p-2 border border-gray-300 rounded-md text-sm">
              <option value="title">По названию</option>
              <option value="duration">По длительности</option>
              <option value="newest">Сначала новые</option>
            </select>
          </div>
        </div>

        <div v-if="materialsStore.loading" class="flex justify-center py-12">
          <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
        </div>

        <div v-else-if="sortedMaterials.length === 0" class="text-center py-12">
          <svg class="h-16 w-16 text-gray-400 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          <h3 class="text-lg font-medium text-gray-900 mb-2">Материалы не найдены</h3>
          <p class="text-gray-600">Попробуйте изменить параметры фильтрации</p>
        </div>

        <div v-else class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
          <MaterialCard v-for="material in sortedMaterials" 
                        :key="material.id" 
                        :material="material" />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useMaterialsStore } from '../stores/materials'
import MaterialCard from '../components/MaterialCard.vue'
import { debounce } from 'lodash'

const materialsStore = useMaterialsStore()
const filters = ref({ ...materialsStore.filters })
const sortBy = ref('title')

const popularTags = computed(() => {
  // Берем первые 10 самых популярных тегов
  return materialsStore.tags.slice(0, 10)
})

const sortedMaterials = computed(() => {
  const materials = [...materialsStore.filteredMaterials]
  
  switch (sortBy.value) {
    case 'title':
      return materials.sort((a, b) => a.title.localeCompare(b.title))
    case 'duration':
      return materials.sort((a, b) => (a.duration_minutes || 0) - (b.duration_minutes || 0))
    case 'newest':
      return materials.sort((a, b) => new Date(b.created_at) - new Date(a.created_at))
    default:
      return materials
  }
})

const applyFilters = () => {
  Object.keys(filters.value).forEach(key => {
    materialsStore.setFilter(key, filters.value[key])
  })
}

const resetFilters = () => {
  filters.value = {
    contentType: null,
    difficulty: null,
    tag: null,
    search: ''
  }
  materialsStore.resetFilters()
}

const debouncedSearch = debounce(() => {
  applyFilters()
}, 500)

onMounted(() => {
  materialsStore.fetchMaterials()
  materialsStore.fetchTags()
})

watch(filters, () => {
  applyFilters()
}, { deep: true })
</script>