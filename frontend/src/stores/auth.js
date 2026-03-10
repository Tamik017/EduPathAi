import { defineStore } from 'pinia'
import api from '../services/api'
import { useToast } from 'vue-toastification'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: JSON.parse(localStorage.getItem('user')) || null,
    token: localStorage.getItem('access_token') || null,
    loading: false,
  }),

  getters: {
    isAuthenticated: (state) => !!state.token,
    userInterests: (state) => {
      if (!state.user?.interests) return []
      return state.user.interests.map(t => t.id)
    },
  },

  actions: {
    async login(username, password) {
      this.loading = true
      const toast = useToast()
      
      try {
        const formData = new URLSearchParams()
        formData.append('username', username)
        formData.append('password', password)
        
        const response = await api.post('/auth/token', formData, {
          headers: {
            'Content-Type': 'application/x-www-form-urlencoded'
          }
        })
        
        if (response.data.access_token) {
          this.token = response.data.access_token
          localStorage.setItem('access_token', this.token)
          await this.fetchUser()
          toast.success('Успешный вход!')
          return true
        }
        return false
      } catch (error) {
        console.error('Login error:', error.response || error)
        if (error.response?.status === 401) {
          toast.error('Неверное имя пользователя или пароль')
        } else {
          toast.error('Ошибка подключения к серверу')
        }
        return false
      } finally {
        this.loading = false
      }
    },

    async register(userData) {
      this.loading = true
      const toast = useToast()
      
      try {
        await api.post('/auth/register', userData)
        toast.success('Регистрация успешна! Теперь можете войти.')
        return true
      } catch (error) {
        console.error('Register error:', error.response || error)
        if (error.response?.status === 400) {
          const detail = error.response.data?.detail
          if (detail?.includes('Username')) {
            toast.error('Имя пользователя уже занято')
          } else if (detail?.includes('Email')) {
            toast.error('Email уже зарегистрирован')
          } else {
            toast.error(detail || 'Ошибка регистрации')
          }
        } else {
          toast.error('Ошибка сервера. Попробуйте позже.')
        }
        return false
      } finally {
        this.loading = false
      }
    },

    async fetchUser() {
      try {
        const response = await api.get('/auth/me')
        this.user = response.data
        localStorage.setItem('user', JSON.stringify(this.user))
        return this.user
      } catch (error) {
        console.error('Error fetching user:', error)
        this.logout()
        return null
      }
    },

    async updateInterests(tagIds) {
      try {
        const response = await api.post('/users/me/interests', tagIds)
        if (response.data) {
          this.user = response.data
          localStorage.setItem('user', JSON.stringify(this.user))
        }
        return true
      } catch (error) {
        console.error('Error updating interests:', error)
        return false
      }
    },

    logout() {
      this.user = null
      this.token = null
      localStorage.removeItem('access_token')
      localStorage.removeItem('user')
      const toast = useToast()
      toast.info('Вы вышли из системы')
      router.push('/')
    },
  },
})