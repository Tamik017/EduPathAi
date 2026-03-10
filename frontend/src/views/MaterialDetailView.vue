<template>
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div v-if="loading" class="flex justify-center py-12">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
    </div>

    <div v-else-if="error" class="text-center py-12">
      <p class="text-red-600">{{ error }}</p>
      <router-link to="/catalog" class="btn-primary mt-4 inline-block">
        Вернуться к каталогу
      </router-link>
    </div>

    <div v-else-if="material" class="space-y-6">
      <!-- Заголовок -->
      <div class="bg-white rounded-lg shadow p-6">
        <div class="flex items-start justify-between mb-4">
          <h1 class="text-3xl font-bold text-gray-900">{{ material.title }}</h1>
          <span class="px-3 py-1 bg-primary-100 text-primary-800 text-sm font-medium rounded-full">
            {{ contentTypeLabel }}
          </span>
        </div>
        
        <div class="flex items-center space-x-4 text-sm text-gray-500 mb-4">
          <div class="flex items-center">
            <svg class="h-4 w-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            {{ formatDuration }}
          </div>
          <div class="flex items-center">
            <svg class="h-4 w-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
            </svg>
            {{ material.author }}
          </div>
          <div class="flex items-center">
            <svg class="h-4 w-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            {{ difficultyLabel }}
          </div>
        </div>

        <!-- Теги -->
        <div class="flex flex-wrap gap-2 mb-4">
          <span v-for="tag in material.tags" :key="tag.id" 
                class="px-3 py-1 bg-gray-100 text-gray-700 text-sm rounded-full">
            {{ tag.name }}
          </span>
        </div>
      </div>

      <!-- Описание -->
      <div class="bg-white rounded-lg shadow p-6">
        <h2 class="text-xl font-semibold mb-4">Описание</h2>
        <p class="text-gray-700 whitespace-pre-line">{{ material.description }}</p>
      </div>

      <!-- Похожие материалы -->
      <div v-if="similarMaterials.length > 0" class="bg-white rounded-lg shadow p-6">
        <h2 class="text-xl font-semibold mb-4">Похожие материалы</h2>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div v-for="item in similarMaterials" :key="item.id" 
               class="p-4 border rounded-lg hover:shadow-md transition cursor-pointer"
               @click="goToMaterial(item.id)">
            <h3 class="font-medium text-primary-600 hover:underline">{{ item.title }}</h3>
            <p class="text-sm text-gray-600 mt-1 line-clamp-2">{{ item.description }}</p>
            <div class="flex items-center mt-2 text-xs text-gray-500">
              <span class="mr-2">{{ item.author }}</span>
              <span>{{ getContentTypeLabel(item.content_type) }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Кнопка перехода к источнику -->
      <div class="flex justify-end">
        <a :href="material.url" target="_blank" 
           class="btn-primary">
          Перейти к материалу
        </a>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useMaterialsStore } from '../stores/materials'
import api from '../services/api'

const route = useRoute()
const router = useRouter()
const materialsStore = useMaterialsStore()

const loading = ref(true)
const error = ref('')
const material = ref(null)
const similarMaterials = ref([])

const contentTypeLabel = computed(() => {
  return getContentTypeLabel(material.value?.content_type)
})

const difficultyLabel = computed(() => {
  const labels = {
    'beginner': 'Начальный',
    'intermediate': 'Средний',
    'advanced': 'Продвинутый'
  }
  return labels[material.value?.difficulty_level] || material.value?.difficulty_level
})

const formatDuration = computed(() => {
  const minutes = material.value?.duration_minutes
  if (!minutes) return 'Не указано'
  
  const hours = Math.floor(minutes / 60)
  const mins = minutes % 60
  
  if (hours === 0) return `${mins} мин`
  if (mins === 0) return `${hours} ч`
  return `${hours} ч ${mins} мин`
})

const getContentTypeLabel = (type) => {
  const labels = {
    'course': 'Курс',
    'article': 'Статья',
    'video': 'Видео'
  }
  return labels[type] || type
}

const fetchMaterial = async () => {
  loading.value = true
  error.value = ''
  
  try {
    const response = await api.get(`/materials/${route.params.id}`)
    material.value = response.data
    
    // Загружаем похожие материалы
    const similarResponse = await api.get(`/materials/${route.params.id}/similar`)
    similarMaterials.value = similarResponse.data
  } catch (err) {
    error.value = 'Материал не найден'
  } finally {
    loading.value = false
  }
}

const goToMaterial = (id) => {
  router.push(`/materials/${id}`)
}

onMounted(() => {
  fetchMaterial()
})
</script>