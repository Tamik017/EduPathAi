<template>
  <nav class="bg-white shadow-lg">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between h-16">
        <div class="flex items-center">
          <router-link to="/" class="flex items-center space-x-2">
            <svg class="h-8 w-8 text-primary-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
            </svg>
            <span class="font-bold text-xl text-gray-800">EduPlatform</span>
          </router-link>
        </div>

        <div class="flex items-center space-x-4">
          <router-link to="/catalog" class="text-gray-700 hover:text-primary-600 px-3 py-2 rounded-md text-sm font-medium">
            Каталог
          </router-link>
          
          <router-link v-if="isAuthenticated" to="/recommendations" class="text-gray-700 hover:text-primary-600 px-3 py-2 rounded-md text-sm font-medium">
            Рекомендации
          </router-link>

          <div v-if="!isAuthenticated" class="flex items-center space-x-2">
            <router-link to="/login" class="btn-secondary text-sm">
              Войти
            </router-link>
            <router-link to="/register" class="btn-primary text-sm">
              Регистрация
            </router-link>
          </div>

          <div v-else class="relative">
            <button @click="toggleDropdown" class="flex items-center space-x-2 focus:outline-none">
              <div class="h-8 w-8 rounded-full bg-primary-600 flex items-center justify-center text-white font-semibold">
                {{ userInitials }}
              </div>
              <span class="text-sm font-medium text-gray-700">{{ user?.username }}</span>
              <svg class="h-4 w-4 text-gray-500" :class="{ 'transform rotate-180': showDropdown }" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
              </svg>
            </button>

            <!-- Выпадающее меню -->
            <div v-if="showDropdown" class="absolute right-0 mt-2 w-48 bg-white rounded-lg shadow-lg py-1 z-50 border border-gray-200">
              <router-link to="/profile" @click="showDropdown = false" class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-100">
                Профиль
              </router-link>
              <button @click="logout" class="block w-full text-left px-4 py-2 text-sm text-red-600 hover:bg-gray-100">
                Выйти
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const showDropdown = ref(false)

const isAuthenticated = computed(() => authStore.isAuthenticated)
const user = computed(() => authStore.user)

const userInitials = computed(() => {
  if (!user.value) return ''
  return user.value.username.slice(0, 2).toUpperCase()
})

const toggleDropdown = () => {
  showDropdown.value = !showDropdown.value
}

const logout = () => {
  authStore.logout()
  showDropdown.value = false
}

// Закрытие меню при клике вне его
const handleClickOutside = (event) => {
  const dropdown = document.querySelector('.relative')
  if (dropdown && !dropdown.contains(event.target)) {
    showDropdown.value = false
  }
}

onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>