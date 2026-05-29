import { defineStore } from 'pinia'
import axios from 'axios'

axios.defaults.baseURL = 'http://localhost:5000'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: JSON.parse(localStorage.getItem('hms_user') || 'null'),
    token: localStorage.getItem('hms_token') || null,
    role: localStorage.getItem('hms_role') || null,
  }),
  getters: {
    isLoggedIn: (state) => !!state.token,
    isAdmin: (state) => state.role === 'admin',
    isDoctor: (state) => state.role === 'doctor',
    isPatient: (state) => state.role === 'patient',
  },
  actions: {
    setAuth(data) {
      this.token = data.token
      this.role = data.role
      this.user = { id: data.user_id, role: data.role }
      localStorage.setItem('hms_token', data.token)
      localStorage.setItem('hms_role', data.role)
      localStorage.setItem('hms_user', JSON.stringify(this.user))
      axios.defaults.headers.common['Authentication-Token'] = data.token
    },
    logout() {
      this.token = null
      this.role = null
      this.user = null
      localStorage.removeItem('hms_token')
      localStorage.removeItem('hms_role')
      localStorage.removeItem('hms_user')
      delete axios.defaults.headers.common['Authentication-Token']
    },
    initAxios() {
      if (this.token) {
        axios.defaults.headers.common['Authentication-Token'] = this.token
      }
    }
  }
})