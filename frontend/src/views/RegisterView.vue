<template>
  <div class="auth-page">
    <div class="auth-left">
      <div class="auth-left-inner">
        <div class="brand">
          <div class="brand-icon"><i class="bi bi-heart-pulse-fill"></i></div>
          <span>MediCare HMS</span>
        </div>
        <h1 class="auth-headline">Join Our<br>Health Network</h1>
        <p class="auth-tagline">Register as a patient and get access to top specialists, easy appointment booking, and your complete health records.</p>
      </div>
    </div>

    <div class="auth-right">
      <div class="auth-box">
        <div class="auth-box-header">
          <h2>Create Account</h2>
          <p>Patient registration</p>
        </div>

        <div v-if="error" class="hms-alert hms-alert-error">
          <i class="bi bi-exclamation-circle me-2"></i>{{ error }}
        </div>
        <div v-if="success" class="hms-alert hms-alert-success">
          <i class="bi bi-check-circle me-2"></i>{{ success }}
        </div>

        <form @submit.prevent="handleRegister">
          <div class="row g-3">
            <div class="col-12">
              <label class="hms-label">Full Name</label>
              <input v-model="form.name" type="text" class="hms-input" placeholder="John Doe" required />
            </div>
            <div class="col-12">
              <label class="hms-label">Email Address</label>
              <input v-model="form.email" type="email" class="hms-input" placeholder="you@example.com" required />
            </div>
            <div class="col-12">
              <label class="hms-label">Password</label>
              <input v-model="form.password" type="password" class="hms-input" placeholder="Min 6 characters" required />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Contact Number</label>
              <input v-model="form.contact_number" type="tel" class="hms-input" placeholder="+91 9876543210" required />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Date of Birth</label>
              <input v-model="form.date_of_birth" type="date" class="hms-input" required />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Gender</label>
              <select v-model="form.gender" class="hms-input">
                <option value="">Select...</option>
                <option value="male">Male</option>
                <option value="female">Female</option>
                <option value="other">Other</option>
              </select>
            </div>
            <div class="col-md-6">
              <label class="hms-label">Address</label>
              <input v-model="form.address" type="text" class="hms-input" placeholder="City, State" />
            </div>
            <div class="col-12 mt-2">
              <button type="submit" class="btn-primary-hms w-100 justify-content-center" :disabled="loading">
                <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
                {{ loading ? 'Creating...' : 'Create Account' }}
              </button>
            </div>
          </div>
        </form>

        <div class="text-center mt-3">
          <span class="text-muted" style="font-size:0.85rem">Already have an account? </span>
          <router-link to="/login" style="font-size:0.85rem; color: var(--primary); font-weight:600;">Sign In</router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()
const form = ref({ name: '', email: '', password: '', contact_number: '', date_of_birth: '', gender: '', address: '' })
const loading = ref(false)
const error = ref('')
const success = ref('')

const handleRegister = async () => {
  loading.value = true
  error.value = ''
  try {
    await axios.post('/api/register', form.value)
    success.value = 'Account created! Redirecting to login...'
    setTimeout(() => router.push('/login'), 1500)
  } catch (e) {
    error.value = e.response?.data?.error || 'Registration failed.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page { display: flex; min-height: 100vh; }
.auth-left {
  width: 40%;
  background: linear-gradient(135deg, #0a3d62 0%, #062a44 100%);
  display: flex; align-items: center; padding: 48px;
  position: relative; overflow: hidden;
}
.auth-left::before {
  content: ''; position: absolute; top: -80px; right: -80px;
  width: 300px; height: 300px; background: rgba(26,188,156,0.08); border-radius: 50%;
}
.auth-left-inner { position: relative; z-index: 1; }
.brand { display: flex; align-items: center; gap: 10px; margin-bottom: 48px; }
.brand-icon {
  width: 40px; height: 40px; background: rgba(26,188,156,0.2);
  border-radius: 10px; display: flex; align-items: center; justify-content: center;
  color: #1abc9c; font-size: 18px;
}
.brand span { font-family: var(--font-display); color: white; font-size: 1.1rem; font-weight: 600; }
.auth-headline { font-family: var(--font-display); font-size: 2.5rem; font-weight: 700; color: white; line-height: 1.2; margin-bottom: 16px; }
.auth-tagline { color: rgba(255,255,255,0.6); font-size: 0.9rem; line-height: 1.6; }
.auth-right { flex: 1; display: flex; align-items: center; justify-content: center; padding: 48px 32px; background: var(--bg-main); }
.auth-box {
  background: white; border-radius: 20px; padding: 36px;
  width: 100%; max-width: 480px; box-shadow: var(--shadow-lg);
  animation: fadeInUp 0.4s ease;
}
.auth-box-header { margin-bottom: 24px; }
.auth-box-header h2 { font-family: var(--font-display); font-size: 1.6rem; font-weight: 700; color: var(--text-dark); margin-bottom: 4px; }
.auth-box-header p { color: var(--text-muted); font-size: 0.9rem; }
@media (max-width: 768px) {
  .auth-left { display: none; }
}
</style>