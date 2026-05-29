<template>
  <aside class="hms-sidebar">
    <!-- Logo -->
    <div class="sidebar-logo">
      <div class="logo-icon">
        <i class="bi bi-heart-pulse-fill"></i>
      </div>
      <div>
        <div class="logo-title">MediCare</div>
        <div class="logo-sub">HMS v2.0</div>
      </div>
    </div>

    <!-- Role badge -->
    <div class="role-badge">
      <i :class="roleIcon"></i>
      <span>{{ roleLabel }}</span>
    </div>

    <!-- Nav Items -->
    <nav class="sidebar-nav">
      <template v-for="item in navItems" :key="item.path">
        <router-link :to="item.path" class="nav-item" :class="{ active: $route.path === item.path }">
          <i :class="item.icon"></i>
          <span>{{ item.label }}</span>
        </router-link>
      </template>
    </nav>

    <!-- Logout -->
    <div class="sidebar-footer">
      <button class="nav-item logout-btn" @click="handleLogout">
        <i class="bi bi-box-arrow-left"></i>
        <span>Logout</span>
      </button>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth'

const auth = useAuthStore()
const router = useRouter()

const roleLabel = computed(() => {
  if (auth.isAdmin) return 'Administrator'
  if (auth.isDoctor) return 'Doctor'
  return 'Patient'
})

const roleIcon = computed(() => {
  if (auth.isAdmin) return 'bi bi-shield-check'
  if (auth.isDoctor) return 'bi bi-person-badge'
  return 'bi bi-person-circle'
})

const adminNav = [
  { path: '/admin', icon: 'bi bi-grid-1x2', label: 'Dashboard' },
  { path: '/admin/departments', icon: 'bi bi-building', label: 'Departments' },
  { path: '/admin/doctors', icon: 'bi bi-person-badge', label: 'Doctors' },
  { path: '/admin/patients', icon: 'bi bi-people', label: 'Patients' },
  { path: '/admin/appointments', icon: 'bi bi-calendar2-check', label: 'Appointments' },
]

const doctorNav = [
  { path: '/doctor', icon: 'bi bi-grid-1x2', label: 'Dashboard' },
  { path: '/doctor/appointments', icon: 'bi bi-calendar2-check', label: 'Appointments' },
  { path: '/doctor/patients', icon: 'bi bi-people', label: 'My Patients' },
  { path: '/doctor/availability', icon: 'bi bi-clock', label: 'Availability' },
]

const patientNav = [
  { path: '/patient', icon: 'bi bi-grid-1x2', label: 'Dashboard' },
  { path: '/patient/appointments', icon: 'bi bi-calendar2-check', label: 'Appointments' },
  { path: '/patient/book', icon: 'bi bi-plus-circle', label: 'Book Appointment' },
  { path: '/patient/history', icon: 'bi bi-file-medical', label: 'Medical History' },
  { path: '/patient/profile', icon: 'bi bi-person-gear', label: 'My Profile' },
]

const navItems = computed(() => {
  if (auth.isAdmin) return adminNav
  if (auth.isDoctor) return doctorNav
  return patientNav
})

const handleLogout = () => {
  auth.logout()
  router.push('/login')
}
</script>

<style scoped>
.sidebar-logo {
  padding: 24px 20px 20px;
  display: flex;
  align-items: center;
  gap: 12px;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}
.logo-icon {
  width: 42px; height: 42px;
  background: rgba(255,255,255,0.15);
  border-radius: 12px;
  display: flex; align-items: center; justify-content: center;
  font-size: 20px;
  color: #1abc9c;
}
.logo-title {
  font-family: var(--font-display);
  font-size: 1.2rem;
  font-weight: 700;
  color: white;
}
.logo-sub {
  font-size: 0.72rem;
  color: rgba(255,255,255,0.45);
  letter-spacing: 0.5px;
}

.role-badge {
  margin: 16px 16px 8px;
  background: rgba(255,255,255,0.1);
  border-radius: 8px;
  padding: 10px 14px;
  display: flex;
  align-items: center;
  gap: 8px;
  color: rgba(255,255,255,0.8);
  font-size: 0.82rem;
  font-weight: 500;
}
.role-badge i { color: #1abc9c; font-size: 14px; }

.sidebar-nav {
  flex: 1;
  padding: 8px 12px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 14px;
  border-radius: 10px;
  color: rgba(255,255,255,0.65);
  text-decoration: none;
  font-size: 0.88rem;
  font-weight: 500;
  transition: all 0.2s;
  cursor: pointer;
  border: none;
  background: transparent;
  width: 100%;
  text-align: left;
}
.nav-item i { font-size: 16px; min-width: 18px; }
.nav-item:hover {
  background: rgba(255,255,255,0.1);
  color: white;
}
.nav-item.active {
  background: rgba(26,188,156,0.2);
  color: #1abc9c;
  font-weight: 600;
}

.sidebar-footer {
  padding: 12px;
  border-top: 1px solid rgba(255,255,255,0.1);
}
.logout-btn:hover {
  background: rgba(231,76,60,0.2);
  color: #e74c3c !important;
}
</style>