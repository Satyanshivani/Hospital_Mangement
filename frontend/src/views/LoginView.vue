<template>
  <div class="auth-page">
    <div class="auth-left">
      <div class="auth-left-inner">
        <div class="brand">
          <div class="brand-icon"><i class="bi bi-heart-pulse-fill"></i></div>
          <span>MediCare HMS</span>
        </div>
        <h1 class="auth-headline">Your Health,<br>Our Priority</h1>
        <p class="auth-tagline">A complete hospital management system for patients, doctors and administrators.</p>
        <div class="feature-list">
          <div class="feature-item" v-for="f in features" :key="f">
            <i class="bi bi-check-circle-fill"></i>
            <span>{{ f }}</span>
          </div>
        </div>
      </div>
    </div>

    <div class="auth-right">
      <div class="auth-box">
        <div class="auth-box-header">
          <h2>Welcome Back</h2>
          <p>Sign in to your account</p>
        </div>

        <div v-if="error" class="hms-alert hms-alert-error">
          <i class="bi bi-exclamation-circle me-2"></i>{{ error }}
        </div>

        <form @submit.prevent="handleLogin">
          <div class="mb-3">
            <label class="hms-label">Email Address</label>
            <div class="input-with-icon">
              <i class="bi bi-envelope"></i>
              <input v-model="form.email" type="email" class="hms-input" placeholder="you@example.com" required />
            </div>
          </div>
          <div class="mb-4">
            <label class="hms-label">Password</label>
            <div class="input-with-icon">
              <i class="bi bi-lock"></i>
              <input v-model="form.password" :type="showPw ? 'text' : 'password'" class="hms-input" placeholder="••••••••" required />
              <button type="button" class="pw-toggle" @click="showPw = !showPw">
                <i :class="showPw ? 'bi bi-eye-slash' : 'bi bi-eye'"></i>
              </button>
            </div>
          </div>
          <button type="submit" class="btn-primary-hms w-100 justify-content-center" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
            <i v-else class="bi bi-box-arrow-in-right"></i>
            {{ loading ? 'Signing in...' : 'Sign In' }}
          </button>
        </form>

        <div class="auth-divider">
          <span>New patient?</span>
        </div>

        <router-link to="/register" class="btn-outline-hms w-100 text-center d-block text-decoration-none" style="line-height: 2.2">
          Create an Account
        </router-link>

        <div class="demo-creds">
          <div class="demo-title">Demo Credentials</div>
          <div class="demo-row" @click="fillDemo('admin@gmail.com','pass')">
            <span><i class="bi bi-shield-check"></i> Admin</span>
            <code>admin@gmail.com / pass</code>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '../store/auth'

const auth = useAuthStore()
const router = useRouter()
const form = ref({ email: '', password: '' })
const loading = ref(false)
const error = ref('')
const showPw = ref(false)

const features = [
  'Role-based access for Admin, Doctors & Patients',
  'Smart appointment booking & management',
  'Complete medical history & prescriptions',
  'Real-time availability scheduling',
]

const fillDemo = (email, pw) => {
  form.value.email = email
  form.value.password = pw
}

const handleLogin = async () => {
  loading.value = true
  error.value = ''
  try {
    const res = await axios.post('/api/login', form.value)
    auth.setAuth(res.data.data)
    router.push('/' + res.data.data.role)
  } catch (e) {
    error.value = e.response?.data?.error || 'Login failed. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  display: flex;
  min-height: 100vh;
}

.auth-left {
  width: 45%;
  background: linear-gradient(135deg, #0a3d62 0%, #062a44 50%, #041e2e 100%);
  display: flex;
  align-items: center;
  padding: 48px;
  position: relative;
  overflow: hidden;
}
.auth-left::before {
  content: '';
  position: absolute;
  top: -80px; right: -80px;
  width: 300px; height: 300px;
  background: rgba(26,188,156,0.1);
  border-radius: 50%;
}
.auth-left::after {
  content: '';
  position: absolute;
  bottom: -60px; left: -60px;
  width: 250px; height: 250px;
  background: rgba(255,255,255,0.04);
  border-radius: 50%;
}

.auth-left-inner { position: relative; z-index: 1; }

.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 48px;
}
.brand-icon {
  width: 40px; height: 40px;
  background: rgba(26,188,156,0.2);
  border-radius: 10px;
  display: flex; align-items: center; justify-content: center;
  color: #1abc9c;
  font-size: 18px;
}
.brand span {
  font-family: var(--font-display);
  color: white;
  font-size: 1.1rem;
  font-weight: 600;
}

.auth-headline {
  font-family: var(--font-display);
  font-size: 2.8rem;
  font-weight: 700;
  color: white;
  line-height: 1.2;
  margin-bottom: 16px;
}
.auth-tagline {
  color: rgba(255,255,255,0.6);
  font-size: 0.95rem;
  line-height: 1.6;
  margin-bottom: 36px;
}

.feature-list { display: flex; flex-direction: column; gap: 12px; }
.feature-item {
  display: flex;
  align-items: center;
  gap: 10px;
  color: rgba(255,255,255,0.8);
  font-size: 0.88rem;
}
.feature-item i { color: #1abc9c; font-size: 14px; }

.auth-right {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 48px 32px;
  background: var(--bg-main);
}

.auth-box {
  background: white;
  border-radius: 20px;
  padding: 40px;
  width: 100%;
  max-width: 420px;
  box-shadow: var(--shadow-lg);
  animation: fadeInUp 0.4s ease;
}

.auth-box-header { margin-bottom: 28px; }
.auth-box-header h2 {
  font-family: var(--font-display);
  font-size: 1.7rem;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 4px;
}
.auth-box-header p { color: var(--text-muted); font-size: 0.9rem; }

.input-with-icon {
  position: relative;
}
.input-with-icon > i:first-child {
  position: absolute;
  left: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-muted);
  font-size: 15px;
  pointer-events: none;
}
.input-with-icon .hms-input {
  padding-left: 40px;
}
.pw-toggle {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  color: var(--text-muted);
  cursor: pointer;
  padding: 0;
  font-size: 15px;
}

.auth-divider {
  text-align: center;
  margin: 20px 0;
  position: relative;
}
.auth-divider::before {
  content: '';
  position: absolute;
  top: 50%; left: 0; right: 0;
  height: 1px;
  background: var(--border);
}
.auth-divider span {
  position: relative;
  background: white;
  padding: 0 12px;
  color: var(--text-muted);
  font-size: 0.82rem;
}

.demo-creds {
  margin-top: 20px;
  background: #f8fafc;
  border-radius: 10px;
  padding: 14px;
}
.demo-title {
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 8px;
}
.demo-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 6px 0;
  font-size: 0.82rem;
  cursor: pointer;
  color: var(--text-dark);
}
.demo-row:hover { color: var(--primary); }
.demo-row i { color: var(--teal); margin-right: 4px; }
.demo-row code { font-size: 0.78rem; color: var(--text-muted); }

@media (max-width: 768px) {
  .auth-left { display: none; }
  .auth-right { padding: 24px 16px; }
}
</style>