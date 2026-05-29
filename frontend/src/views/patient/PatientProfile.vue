<template>
  <DashboardLayout title="My Profile" subtitle="Update your personal information">
    <div class="row g-4" style="max-width: 900px">
      <!-- Profile Card -->
      <div class="col-md-4 fade-in-up stagger-1">
        <div class="hms-card p-4 text-center">
          <div class="profile-avatar mx-auto mb-3">{{ initials }}</div>
          <h6 style="font-family:var(--font-display); font-size:1.1rem; margin-bottom:4px">{{ form.name }}</h6>
          <div style="font-size:0.82rem; color:var(--text-muted) ">{{ form.email }}</div>
          <div class="mt-3">
            <span class="status-badge badge-completed">Active Patient</span>
          </div>
          <hr style="border-color:var(--border); margin: 16px 0">
          <div class="profile-meta">
            <div class="meta-row">
              <i class="bi bi-telephone"></i>
              <span>{{ form.contact_number || '—' }}</span>
            </div>
            <div class="meta-row">
              <i class="bi bi-geo-alt"></i>
              <span>{{ form.address || '—' }}</span>
            </div>
            <div class="meta-row">
              <i class="bi bi-calendar3"></i>
              <span>{{ form.date_of_birth || '—' }}</span>
            </div>
            <div class="meta-row">
              <i class="bi bi-person"></i>
              <span class="text-capitalize">{{ form.gender || '—' }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Edit Form -->
      <div class="col-md-8 fade-in-up stagger-2">
        <div class="hms-card p-4">
          <h6 style="font-family:var(--font-display); font-size:1rem; margin-bottom:20px; font-weight:600">
            Edit Information
          </h6>

          <div v-if="success" class="hms-alert hms-alert-success">
            <i class="bi bi-check-circle me-2"></i>{{ success }}
          </div>
          <div v-if="error" class="hms-alert hms-alert-error">
            <i class="bi bi-exclamation-circle me-2"></i>{{ error }}
          </div>

          <div v-if="loading" class="text-center p-4">
            <div class="spinner-border spinner-border-sm text-primary"></div>
          </div>

          <form v-else @submit.prevent="saveProfile">
            <div class="row g-3">
              <div class="col-md-6">
                <label class="hms-label">Full Name</label>
                <input v-model="form.name" type="text" class="hms-input" required />
              </div>
              <div class="col-md-6">
                <label class="hms-label">Email</label>
                <input v-model="form.email" type="email" class="hms-input" required />
              </div>
              <div class="col-md-6">
                <label class="hms-label">Contact Number</label>
                <input v-model="form.contact_number" type="tel" class="hms-input" />
              </div>
              <div class="col-md-6">
                <label class="hms-label">Date of Birth</label>
                <input v-model="form.date_of_birth" type="date" class="hms-input" />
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
                <input v-model="form.address" type="text" class="hms-input" />
              </div>
              <div class="col-12">
                <hr style="border-color:var(--border)">
                <h6 style="font-size:0.88rem; font-weight:600; margin-bottom:12px">Change Password (optional)</h6>
              </div>
              <div class="col-md-6">
                <label class="hms-label">New Password</label>
                <input v-model="form.password" type="password" class="hms-input" placeholder="Leave blank to keep current" />
              </div>
            </div>
            <div class="d-flex gap-2 mt-4">
              <button type="submit" class="btn-primary-hms" :disabled="saving">
                <span v-if="saving" class="spinner-border spinner-border-sm me-1"></span>
                <i v-else class="bi bi-check2"></i>
                Save Changes
              </button>
              <button type="button" class="btn-outline-hms" @click="loadProfile">
                <i class="bi bi-arrow-clockwise"></i> Reset
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import DashboardLayout from '../../components/DashboardLayout.vue'
import { useAuthStore } from '../../store/auth'
import axios from 'axios'

const auth = useAuthStore()
const loading = ref(true)
const saving  = ref(false)
const success = ref('')
const error   = ref('')

const form = ref({
  name: '', email: '', contact_number: '',
  date_of_birth: '', gender: '', address: '', password: ''
})

const initials = computed(() =>
  form.value.name.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2) || '?'
)

const loadProfile = async () => {
  loading.value = true
  try {
    const r = await axios.get(`/api/patient/${auth.user.id}`)
    const d = r.data.data
    form.value = {
      name: d.name || '',
      email: d.email || '',
      contact_number: d.contact_number || '',
      date_of_birth: d.date_of_birth || '',
      gender: d.gender || '',
      address: d.address || '',
      password: ''
    }
  } catch (e) {
    error.value = 'Could not load profile.'
  } finally {
    loading.value = false
  }
}

const saveProfile = async () => {
  saving.value = true
  success.value = ''
  error.value   = ''
  try {
    const payload = { ...form.value }
    if (!payload.password) delete payload.password
    await axios.patch(`/api/patient/${auth.user.id}`, payload)
    success.value = 'Profile updated successfully!'
    form.value.password = ''
  } catch (e) {
    error.value = e.response?.data?.error || 'Error saving profile.'
  } finally {
    saving.value = false
  }
}

onMounted(loadProfile)
</script>

<style scoped>
.profile-avatar {
  width: 80px; height: 80px;
  border-radius: 20px;
  background: linear-gradient(135deg, var(--primary), var(--teal));
  color: white;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.6rem; font-weight: 700; font-family: var(--font-display);
}
.profile-meta { display: flex; flex-direction: column; gap: 8px; text-align: left; }
.meta-row { display: flex; align-items: center; gap: 8px; font-size: 0.82rem; color: var(--text-dark); }
.meta-row i { color: var(--primary); font-size: 13px; min-width: 16px; }
</style>