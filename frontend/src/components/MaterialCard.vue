<template>
  <div class="card h-full flex flex-col">
    <div class="p-6 flex-1">
      <div class="flex items-start justify-between mb-4">
        <span class="px-3 py-1 bg-primary-100 text-primary-800 text-xs font-medium rounded-full">
          {{ contentTypeLabel }}
        </span>
        <span v-if="material.relevance_score !== undefined" class="flex items-center text-sm font-medium text-primary-600">
          <svg class="h-4 w-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
            <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
          </svg>
          {{ material.relevance_score }}
        </span>
      </div>

      <h3 class="text-lg font-semibold text-gray-900 mb-2 line-clamp-2">
        {{ material.title }}
      </h3>
      
      <p class="text-gray-600 text-sm mb-4 line-clamp-3">
        {{ material.description }}
      </p>

      <div class="flex flex-wrap gap-2 mb-4">
        <span v-for="tag in material.tags" :key="tag.id" 
              class="px-2 py-1 bg-gray-100 text-gray-700 text-xs rounded-full">
          {{ tag.name }}
        </span>
      </div>

      <div class="flex items-center text-sm text-gray-500 space-x-4">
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
      </div>
    </div>

    <div class="border-t border-gray-100 p-4">
      <router-link :to="`/materials/${material.id}`" 
                   class="btn-primary w-full text-center block">
        Подробнее
      </router-link>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  material: {
    type: Object,
    required: true
  }
})

const contentTypeLabel = computed(() => {
  const types = {
    'course': 'Курс',
    'article': 'Статья',
    'video': 'Видео'
  }
  return types[props.material.content_type] || props.material.content_type
})

const formatDuration = computed(() => {
  const minutes = props.material.duration_minutes
  if (!minutes) return 'Не указано'
  
  const hours = Math.floor(minutes / 60)
  const mins = minutes % 60
  
  if (hours === 0) return `${mins} мин`
  if (mins === 0) return `${hours} ч`
  return `${hours} ч ${mins} мин`
})
</script>