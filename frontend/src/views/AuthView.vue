<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
    <div class="max-w-md w-full space-y-8">
      <div>
        <h2 class="mt-6 text-center text-3xl font-extrabold text-gray-900">
          {{ isLogin ? 'Вход в систему' : 'Регистрация' }}
        </h2>
        <p class="mt-2 text-center text-sm text-gray-600">
          {{ isLogin ? 'Нет аккаунта?' : 'Уже есть аккаунт?' }}
          <router-link 
            :to="isLogin ? '/register' : '/login'" 
            class="font-medium text-primary-600 hover:text-primary-500 transition-colors"
          >
            {{ isLogin ? 'Зарегистрироваться' : 'Войти' }}
          </router-link>
        </p>
      </div>

      <form class="mt-8 space-y-6" @submit.prevent="handleSubmit" novalidate>
        <!-- Ошибки валидации -->
        <Transition
          enter-active-class="transition duration-200 ease-out"
          enter-from-class="transform scale-95 opacity-0"
          enter-to-class="transform scale-100 opacity-100"
          leave-active-class="transition duration-150 ease-in"
          leave-from-class="transform scale-100 opacity-100"
          leave-to-class="transform scale-95 opacity-0"
        >
          <div 
            v-if="Object.keys(errors).length > 0" 
            class="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg relative"
            role="alert"
          >
            <ul class="list-disc list-inside text-sm space-y-1">
              <li v-for="(error, field) in errors" :key="field">{{ error }}</li>
            </ul>
          </div>
        </Transition>

        <div class="space-y-4">
          <!-- Имя пользователя -->
          <div>
            <label for="username" class="block text-sm font-medium text-gray-700 mb-1">
              Имя пользователя
            </label>
            <input 
              id="username" 
              v-model="form.username" 
              type="text" 
              required
              @blur="validateField('username')"
              @input="validateField('username')"
              :class="[
                'appearance-none relative block w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition duration-200 sm:text-sm',
                errors.username 
                  ? 'border-red-300 bg-red-50 text-red-900 placeholder-red-300' 
                  : 'border-gray-300 placeholder-gray-400'
              ]"
              :placeholder="isLogin ? 'Введите имя пользователя' : 'Придумайте имя пользователя'"
              autocomplete="username"
            >
            <p class="mt-1 text-xs text-gray-500">
              Только латинские буквы, цифры и символ _ (от 3 до 20 символов)
            </p>
          </div>
          
          <!-- Email (только для регистрации) -->
          <div v-if="!isLogin">
            <label for="email" class="block text-sm font-medium text-gray-700 mb-1">
              Email
            </label>
            <input 
              id="email" 
              v-model="form.email" 
              type="email" 
              required
              @blur="validateField('email')"
              @input="validateField('email')"
              :class="[
                'appearance-none relative block w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition duration-200 sm:text-sm',
                errors.email 
                  ? 'border-red-300 bg-red-50 text-red-900 placeholder-red-300' 
                  : 'border-gray-300 placeholder-gray-400'
              ]"
              placeholder="example@domain.com"
              autocomplete="email"
            >
            <p class="mt-1 text-xs text-gray-500">
              Формат: name@domain.com (только латинские буквы)
            </p>
          </div>
          
          <!-- Пароль -->
          <div>
            <label for="password" class="block text-sm font-medium text-gray-700 mb-1">
              Пароль
            </label>
            <input 
              id="password" 
              v-model="form.password" 
              type="password" 
              required
              @blur="validateField('password')"
              @input="validateField('password')"
              :class="[
                'appearance-none relative block w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition duration-200 sm:text-sm',
                errors.password 
                  ? 'border-red-300 bg-red-50 text-red-900 placeholder-red-300' 
                  : 'border-gray-300 placeholder-gray-400'
              ]"
              :placeholder="isLogin ? 'Введите пароль' : 'Придумайте пароль'"
              autocomplete="current-password"
            >
            <p class="mt-1 text-xs text-gray-500">
              Минимум 6 символов
            </p>
          </div>
        </div>

        <!-- Сообщение об ошибке с сервера -->
        <Transition
          enter-active-class="transition duration-200 ease-out"
          enter-from-class="transform -translate-y-2 opacity-0"
          enter-to-class="transform translate-y-0 opacity-100"
        >
          <div 
            v-if="serverError" 
            class="text-sm text-center text-red-600 bg-red-50 border border-red-200 rounded-lg px-4 py-3"
            role="alert"
          >
            {{ serverError }}
          </div>
        </Transition>

        <div>
          <button 
            type="submit" 
            :disabled="loading || !isFormValid"
            class="group relative w-full flex justify-center py-3 px-4 border border-transparent text-sm font-medium rounded-lg text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed transition duration-200"
          >
            <span v-if="loading" class="flex items-center">
              <svg class="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              Обработка...
            </span>
            <span v-else class="flex items-center">
              {{ isLogin ? 'Войти' : 'Зарегистрироваться' }}
              <svg v-if="!isLogin" class="ml-2 h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z" />
              </svg>
            </span>
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useToast } from 'vue-toastification'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()
const toast = useToast()

const isLogin = computed(() => route.path === '/login')

// Начальное состояние формы
const form = ref({
  username: '',
  email: '',
  password: ''
})

const errors = ref({})
const serverError = ref('')
const loading = ref(false)

// Регулярные выражения для валидации
const USERNAME_REGEX = /^[a-zA-Z0-9_]{3,20}$/
const EMAIL_REGEX = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/
const HAS_RUSSIAN = /[а-яА-Я]/

// Валидация поля
const validateField = (field) => {
  const value = form.value[field]?.trim() || ''
  
  switch (field) {
    case 'username':
      if (!value) {
        errors.value.username = 'Имя пользователя обязательно'
      } else if (value.length < 3) {
        errors.value.username = 'Имя пользователя должно содержать минимум 3 символа'
      } else if (value.length > 20) {
        errors.value.username = 'Имя пользователя должно содержать максимум 20 символов'
      } else if (!/^[a-zA-Z0-9_]+$/.test(value)) {
        errors.value.username = 'Имя пользователя может содержать только английские буквы, цифры и символ _'
      } else {
        delete errors.value.username
      }
      break
      
    case 'email':
      if (!isLogin.value && !value) {
        errors.value.email = 'Email обязателен'
      } else if (value && !EMAIL_REGEX.test(value)) {
        errors.value.email = 'Введите корректный email (например: name@domain.com)'
      } else if (value && HAS_RUSSIAN.test(value)) {
        errors.value.email = 'Email должен содержать только латинские буквы'
      } else {
        delete errors.value.email
      }
      break
      
    case 'password':
      if (!value) {
        errors.value.password = 'Пароль обязателен'
      } else if (value.length < 6) {
        errors.value.password = 'Пароль должен содержать минимум 6 символов'
      } else {
        delete errors.value.password
      }
      break
  }
}

// Валидация всей формы
const validateForm = () => {
  validateField('username')
  if (!isLogin.value) validateField('email')
  validateField('password')
  return Object.keys(errors.value).length === 0
}

// Проверка валидности формы
const isFormValid = computed(() => {
  const hasRequiredFields = form.value.username && form.value.password
  if (!isLogin.value && !form.value.email) return false
  return hasRequiredFields && Object.keys(errors.value).length === 0
})

// Сброс формы при переключении режима
watch(() => route.path, () => {
  form.value = { username: '', email: '', password: '' }
  errors.value = {}
  serverError.value = ''
})

// Обработка отправки формы
const handleSubmit = async () => {
  if (!validateForm()) {
    return
  }
  
  loading.value = true
  serverError.value = ''
  
  try {
    let success
    if (isLogin.value) {
      success = await authStore.login(form.value.username, form.value.password)
      if (success) {
        await router.push('/profile')
      }
    } else {
      success = await authStore.register({
        username: form.value.username,
        email: form.value.email,
        password: form.value.password
      })
      if (success) {
        await router.push('/login')
      }
    }
    
    if (success === false) {
      serverError.value = isLogin.value 
        ? 'Неверное имя пользователя или пароль' 
        : 'Пользователь с таким именем или email уже существует'
    }
  } catch (err) {
    console.error('Auth error:', err)
    serverError.value = 'Ошибка подключения к серверу. Проверьте соединение.'
  } finally {
    loading.value = false
  }
}
</script>