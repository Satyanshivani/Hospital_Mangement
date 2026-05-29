import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../store/auth'

// Auth
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'

// Admin
import AdminDashboard from '../views/admin/AdminDashboard.vue'
import AdminDoctors from '../views/admin/AdminDoctors.vue'
import AdminPatients from '../views/admin/AdminPatients.vue'
import AdminAppointments from '../views/admin/AdminAppointments.vue'
import AdminDepartments from '../views/admin/AdminDepartments.vue'

// Doctor
import DoctorDashboard from '../views/doctor/DoctorDashboard.vue'
import DoctorAppointments from '../views/doctor/DoctorAppointments.vue'
import DoctorAvailability from '../views/doctor/DoctorAvailability.vue'
import DoctorPatients from '../views/doctor/DoctorPatients.vue'

// Patient
import PatientDashboard from '../views/patient/PatientDashboard.vue'
import PatientAppointments from '../views/patient/PatientAppointments.vue'
import PatientProfile from '../views/patient/PatientProfile.vue'
import PatientHistory from '../views/patient/PatientHistory.vue'
import BookAppointment from '../views/patient/BookAppointment.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: LoginView, meta: { guest: true } },
  { path: '/register', component: RegisterView, meta: { guest: true } },

  // Admin routes
  { path: '/admin', component: AdminDashboard, meta: { role: 'admin' } },
  { path: '/admin/doctors', component: AdminDoctors, meta: { role: 'admin' } },
  { path: '/admin/patients', component: AdminPatients, meta: { role: 'admin' } },
  { path: '/admin/appointments', component: AdminAppointments, meta: { role: 'admin' } },
  { path: '/admin/departments', component: AdminDepartments, meta: { role: 'admin' } },

  // Doctor routes
  { path: '/doctor', component: DoctorDashboard, meta: { role: 'doctor' } },
  { path: '/doctor/appointments', component: DoctorAppointments, meta: { role: 'doctor' } },
  { path: '/doctor/availability', component: DoctorAvailability, meta: { role: 'doctor' } },
  { path: '/doctor/patients', component: DoctorPatients, meta: { role: 'doctor' } },

  // Patient routes
  { path: '/patient', component: PatientDashboard, meta: { role: 'patient' } },
  { path: '/patient/appointments', component: PatientAppointments, meta: { role: 'patient' } },
  { path: '/patient/profile', component: PatientProfile, meta: { role: 'patient' } },
  { path: '/patient/history', component: PatientHistory, meta: { role: 'patient' } },
  { path: '/patient/book', component: BookAppointment, meta: { role: 'patient' } },
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const auth = useAuthStore()
  auth.initAxios()

  if (to.meta.guest) {
    if (auth.isLoggedIn) {
      return next('/' + auth.role)
    }
    return next()
  }

  if (!auth.isLoggedIn) return next('/login')

  if (to.meta.role && auth.role !== to.meta.role) {
    return next('/' + auth.role)
  }

  next()
})

export default router