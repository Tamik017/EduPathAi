<template>
  <div class="min-h-screen bg-gradient-to-b from-primary-50 to-white">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
      <div class="text-center">
        <h1 class="text-5xl font-bold text-gray-900 mb-6">
          Персонализированное образование
          <span class="text-primary-600">с AI</span>
        </h1>
        <p class="text-xl text-gray-600 mb-10 max-w-3xl mx-auto">
          Наша платформа помогает студентам находить идеальные учебные материалы, 
          основываясь на их интересах и предпочтениях
        </p>
        
        <div class="flex justify-center space-x-4">
          <router-link to="/catalog" class="btn-primary text-lg px-8 py-3">
            Начать обучение
          </router-link>
          <router-link to="/register" v-if="!isAuthenticated" class="btn-secondary text-lg px-8 py-3">
            Зарегистрироваться
          </router-link>
        </div>
      </div>

      <div class="mt-20 grid grid-cols-1 md:grid-cols-3 gap-8">
        <div class="text-center p-6">
          <div class="h-16 w-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
            <svg class="h-8 w-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
            </svg>
          </div>
          <h3 class="text-xl font-semibold mb-2">Большая база материалов</h3>
          <p class="text-gray-600">Более 100 курсов, статей и видео по различным направлениям</p>
        </div>

        <div class="text-center p-6">
          <div class="h-16 w-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
            <svg class="h-8 w-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4" />
            </svg>
          </div>
          <h3 class="text-xl font-semibold mb-2">Персонализация</h3>
          <p class="text-gray-600">Умный алгоритм подбирает материалы под ваши интересы</p>
        </div>

        <div class="text-center p-6">
          <div class="h-16 w-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
            <svg class="h-8 w-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
            </svg>
          </div>
          <h3 class="text-xl font-semibold mb-2">Командная работа</h3>
          <p class="text-gray-600">Работайте в группах и делитесь найденными материалами</p>
        </div>
      </div>

      <div class="mt-20 bg-white rounded-xl shadow-xl p-8">
        <h2 class="text-3xl font-bold text-center mb-8">Как это работает?</h2>
        
        <div class="grid grid-cols-1 md:grid-cols-4 gap-6">
          <div class="text-center">
            <div class="h-12 w-12 bg-primary-600 text-white rounded-full flex items-center justify-center mx-auto mb-4 text-xl font-bold">1</div>
            <h4 class="font-semibold mb-2">Регистрация</h4>
            <p class="text-sm text-gray-600">Создайте аккаунт на платформе</p>
          </div>
          
          <div class="text-center">
            <div class="h-12 w-12 bg-primary-600 text-white rounded-full flex items-center justify-center mx-auto mb-4 text-xl font-bold">2</div>
            <h4 class="font-semibold mb-2">Выбор интересов</h4>
            <p class="text-sm text-gray-600">Укажите темы, которые вас интересуют</p>
          </div>
          
          <div class="text-center">
            <div class="h-12 w-12 bg-primary-600 text-white rounded-full flex items-center justify-center mx-auto mb-4 text-xl font-bold">3</div>
            <h4 class="font-semibold mb-2">Анализ</h4>
            <p class="text-sm text-gray-600">AI анализирует ваши предпочтения</p>
          </div>
          
          <div class="text-center">
            <div class="h-12 w-12 bg-primary-600 text-white rounded-full flex items-center justify-center mx-auto mb-4 text-xl font-bold">4</div>
            <h4 class="font-semibold mb-2">Рекомендации</h4>
            <p class="text-sm text-gray-600">Получайте персонализированные подборки</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const isAuthenticated = computed(() => authStore.isAuthenticated)
</script>