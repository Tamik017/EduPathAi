<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div class="flex justify-between items-center mb-8">
      <h1 class="text-3xl font-bold text-gray-900">Персональные рекомендации</h1>
      
      <router-link to="/profile" class="btn-secondary">
        Настроить интересы
      </router-link>
    </div>

    <div v-if="!authStore.isAuthenticated" class="text-center py-12">
      <svg class="h-16 w-16 text-gray-400 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
      </svg>
      <h3 class="text-lg font-medium text-gray-900 mb-2">Требуется авторизация</h3>
      <p class="text-gray-600 mb-4">Войдите в систему, чтобы получать персональные рекомендации</p>
      <router-link to="/login" class="btn-primary">
        Войти
      </router-link>
    </div>

    <div v-else-if="authStore.userInterests.length === 0" class="text-center py-12">
      <svg class="h-16 w-16 text-gray-400 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 3v4M3 5h4M6 17v4m-2-2h4m5-16l2.286 6.857L21 12l-5.714 2.143L13 21l-2.286-6.857L5 12l5.714-2.143L13 3z" />
      </svg>
      <h3 class="text-lg font-medium text-gray-900 mb-2">Выберите свои интересы</h3>
      <p class="text-gray-600 mb-4">Укажите темы, которые вас интересуют, чтобы мы могли подобрать материалы</p>
      <router-link to="/profile" class="btn-primary">
        Настроить интересы
      </router-link>
    </div>

    <div v-else>
      <div class="mb-6">
        <h2 class="text-lg font-semibold text-gray-900 mb-3">Ваши интересы:</h2>
        <div class="flex flex-wrap gap-2">
          <span v-for="tag in userInterestTags" :key="tag.id"
                class="px-3 py-1 bg-primary-100 text-primary-800 text-sm rounded-full">
            {{ tag.name }}
          </span>
        </div>
      </div>

      <div v-if="materialsStore.loading" class="flex justify-center py-12">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>

      <div v-else-if="materialsStore.recommendations.length === 0" class="text-center py-12">
        <svg class="h-16 w-16 text-gray-400 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
        </svg>
        <h3 class="text-lg font-medium text-gray-900 mb-2">Нет рекомендаций</h3>
        <p class="text-gray-600">Пока нет материалов, соответствующих вашим интересам</p>
      </div>

      <div v-else>
        <div class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
          <MaterialCard v-for="material in materialsStore.recommendations" 
                        :key="material.id" 
                        :material="material" />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useAuthStore } from '../stores/auth'
import { useMaterialsStore } from '../stores/materials'
import MaterialCard from '../components/MaterialCard.vue'

const authStore = useAuthStore()
const materialsStore = useMaterialsStore()

const userInterestTags = computed(() => {
  if (!authStore.user || !materialsStore.tags.length) return []
  
  return materialsStore.tags.filter(tag => 
    authStore.userInterests.includes(tag.id)
  )
})

onMounted(() => {
  if (authStore.isAuthenticated) {
    materialsStore.fetchRecommendations()
    materialsStore.fetchTags()
  }
})
</script>