<template>
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <h1 class="text-3xl font-bold text-gray-900 mb-8">Профиль пользователя</h1>

    <div v-if="!authStore.isAuthenticated" class="text-center py-12">
      <p class="text-gray-600 mb-4">Войдите в систему, чтобы просмотреть профиль</p>
      <router-link to="/login" class="btn-primary">
        Войти
      </router-link>
    </div>

    <div v-else-if="loading" class="flex justify-center py-12">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
    </div>

    <div v-else class="space-y-6">
      <!-- Основная информация -->
      <div class="bg-white rounded-lg shadow p-6">
        <div class="flex items-center space-x-4">
          <div class="h-20 w-20 rounded-full bg-primary-600 flex items-center justify-center text-white text-2xl font-bold">
            {{ userInitials }}
          </div>
          <div>
            <h2 class="text-2xl font-bold text-gray-900">{{ authStore.user?.username }}</h2>
            <p class="text-gray-600">{{ authStore.user?.email }}</p>
            <p class="text-sm text-gray-500 mt-1">
              Зарегистрирован: {{ formatDate(authStore.user?.created_at) }}
            </p>
          </div>
        </div>
      </div>

      <!-- Настройка интересов -->
      <div class="bg-white rounded-lg shadow p-6">
        <h3 class="text-lg font-semibold mb-4">Мои интересы</h3>
        
        <div v-if="materialsStore.tags.length === 0" class="text-center py-4">
          <p class="text-gray-600">Загрузка тегов...</p>
        </div>

        <div v-else>
          <TagSelector 
            v-model="selectedInterests"
            :tags="materialsStore.tags"
          />

          <!-- Информационное сообщение -->
          <div v-if="selectedInterests.length === 0" class="mt-2 text-sm text-gray-500">
            Выберите интересы, чтобы получать персонализированные рекомендации
          </div>

          <div class="mt-6 flex justify-end space-x-3">
            <button @click="cancelChanges" 
                    class="px-4 py-2 border border-gray-300 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
                    :disabled="saving || !hasChanges">
              Отмена
            </button>
            <button @click="saveInterests" 
                    class="px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
                    :disabled="saving || !hasChanges">
              <span v-if="saving" class="flex items-center">
                <svg class="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                Сохранение...
              </span>
              <span v-else>Сохранить интересы</span>
            </button>
          </div>
        </div>
      </div>

      <!-- История просмотров -->
      <div class="bg-white rounded-lg shadow p-6">
        <h3 class="text-lg font-semibold mb-4">Недавно просмотренные</h3>
        
        <div v-if="viewedMaterials.length === 0" class="text-center py-4">
          <p class="text-gray-600">Вы еще не просматривали материалы</p>
        </div>

        <div v-else class="space-y-4">
          <div v-for="material in viewedMaterials" :key="material.id" 
               class="flex items-center justify-between p-4 hover:bg-gray-50 rounded-lg transition cursor-pointer"
               @click="goToMaterial(material.id)">
            <div class="flex-1">
              <h4 class="font-medium text-gray-900">{{ material.title }}</h4>
              <p class="text-sm text-gray-600">{{ material.author }}</p>
            </div>
            <span class="text-primary-600 hover:text-primary-800 text-sm font-medium">
              Открыть →
            </span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useMaterialsStore } from '../stores/materials'
import { useToast } from 'vue-toastification'
import TagSelector from '../components/TagSelector.vue'
import api from '../services/api'

const router = useRouter()
const authStore = useAuthStore()
const materialsStore = useMaterialsStore()
const toast = useToast()

const loading = ref(false)
const saving = ref(false)
const selectedInterests = ref([])
const viewedMaterials = ref([])

// Инициалы пользователя для аватарки
const userInitials = computed(() => {
  if (!authStore.user) return ''
  return authStore.user.username.slice(0, 2).toUpperCase()
})

// Проверяем, были ли изменения в интересах
const hasChanges = computed(() => {
  const currentIds = [...selectedInterests.value].map(id => Number(id)).sort()
  const originalIds = (authStore.user?.interests || []).map(t => t.id).sort()
  return JSON.stringify(currentIds) !== JSON.stringify(originalIds)
})

// Загрузка данных при монтировании компонента
onMounted(async () => {
  loading.value = true
  try {
    // Загружаем теги
    await materialsStore.fetchTags()
    
    // Загружаем интересы пользователя
    if (authStore.user?.interests) {
      selectedInterests.value = authStore.user.interests.map(t => t.id)
    }
    
    // Загружаем историю просмотров
    await fetchViewedMaterials()
  } catch (error) {
    console.error('Error loading profile:', error)
    toast.error('Ошибка при загрузке профиля')
  } finally {
    loading.value = false
  }
})

// Загрузка истории просмотров
const fetchViewedMaterials = async () => {
  try {
    const response = await api.get('/users/me/viewed-materials')
    viewedMaterials.value = response.data.slice(0, 5)
  } catch (error) {
    console.error('Error fetching viewed materials:', error)
  }
}

// Сохранение интересов
const saveInterests = async () => {
  saving.value = true
  
  try {
    const response = await api.post('/users/me/interests', selectedInterests.value)
    
    if (response.data) {
      // Обновляем данные пользователя
      authStore.user = response.data
      localStorage.setItem('user', JSON.stringify(response.data))
      
      // Обновляем рекомендации
      await materialsStore.fetchRecommendations()
      
      toast.success('Интересы успешно сохранены')
    }
  } catch (error) {
    console.error('Error saving interests:', error)
    if (error.response?.status === 400) {
      toast.error(error.response.data?.detail || 'Ошибка при сохранении интересов')
    } else {
      toast.error('Ошибка сервера')
    }
  } finally {
    saving.value = false
  }
}

// Отмена изменений
const cancelChanges = () => {
  if (authStore.user?.interests) {
    selectedInterests.value = authStore.user.interests.map(t => t.id)
  } else {
    selectedInterests.value = []
  }
  toast.info('Изменения отменены')
}

// Переход к материалу
const goToMaterial = (id) => {
  router.push(`/materials/${id}`)
}

// Форматирование даты
const formatDate = (dateString) => {
  if (!dateString) return ''
  return new Date(dateString).toLocaleDateString('ru-RU', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}
</script>