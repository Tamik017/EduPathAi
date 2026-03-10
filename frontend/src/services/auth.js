import api from './api'

class AuthService {
  async login(username, password) {
    const formData = new FormData()
    formData.append('username', username)
    formData.append('password', password)
    
    const response = await api.post('/auth/token', formData)
    if (response.data.access_token) {
      localStorage.setItem('access_token', response.data.access_token)
    }
    return response.data
  }

  async register(userData) {
    return api.post('/auth/register', userData)
  }

  async getCurrentUser() {
    return api.get('/auth/me')
  }

  logout() {
    localStorage.removeItem('access_token')
  }

  getToken() {
    return localStorage.getItem('access_token')
  }

  isAuthenticated() {
    return !!this.getToken()
  }
}

export default new AuthService()