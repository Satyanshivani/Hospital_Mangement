<template>
  <DashboardLayout title="Patient Dashboard" subtitle="Your health overview" :name="patientName">
    <!-- Quick stats -->
    <div class="row g-4 mb-4">
      <div class="col-sm-4 fade-in-up stagger-1">
        <div class="stat-card blue">
          <div class="stat-icon" style="background:#ebf8ff; color:#2b6cb0"><i class="bi bi-calendar2-check"></i></div>
          <div class="stat-value">{{ upcomingCount }}</div>
          <div class="stat-label">Upcoming</div>
        </div>
      </div>
      <div class="col-sm-4 fade-in-up stagger-2">
        <div class="stat-card teal">
          <div class="stat-icon" style="background:#e6fffa; color:#276749"><i class="bi bi-check2-all"></i></div>
          <div class="stat-value">{{ completedCount }}</div>
          <div class="stat-label">Completed</div>
        </div>
      </div>
      <div class="col-sm-4 fade-in-up stagger-3">
        <div class="stat-card warm">
          <div class="stat-icon" style="background:#fffbeb; color:#b7791f"><i class="bi bi-building"></i></div>
          <div class="stat-value">{{ departments.length }}</div>
          <div class="stat-label">Departments</div>
        </div>
      </div>
    </div>

    <div class="row g-4">
      <!-- Departments -->
      <div class="col-lg-5 fade-in-up stagger-2">
        <div class="hms-card">
          <div class="card-header-hms p-4 pb-2">
            <h6>Departments</h6>
            <router-link to="/patient/book" class="view-all">Book <i class="bi bi-arrow-right"></i></router-link>
          </div>
          <div class="dept-list">
            <div v-for="dept in departments" :key="dept.id" class="dept-item" @click="viewDept(dept)">
              <div class="dept-icon-sm"><i class="bi bi-building-heart"></i></div>
              <div>
                <div class="fw-semibold" style="font-size:0.88rem">{{ dept.dep_name }}</div>
                <div style="font-size:0.76rem; color:var(--text-muted)">{{ dept.description?.slice(0, 50) }}...</div>
              </div>
              <i class="bi bi-chevron-right ms-auto text-muted"></i>
            </div>
          </div>
        </div>
      </div>

      <!-- Upcoming Appointments -->
      <div class="col-lg-7 fade-in-up stagger-3">
        <div class="hms-card">
          <div class="card-header-hms p-4 pb-2">
            <h6>Upcoming Appointments</h6>
            <router-link to="/patient/appointments" class="view-all">All <i class="bi bi-arrow-right"></i></router-link>
          </div>
          <div v-if="loading" class="text-center p-4"><div class="spinner-border spinner-border-sm text-primary"></div></div>
          <div v-else-if="upcomingApts.length === 0" class="empty-state p-5">
            <i class="bi bi-calendar2"></i>
            <p>No upcoming appointments</p>
            <router-link to="/patient/book" class="btn-primary-hms" style="text-decoration:none">Book Now</router-link>
          </div>
          <div v-else>
            <div v-for="apt in upcomingApts.slice(0,4)" :key="apt.id" class="apt-card-item">
              <div class="apt-date">
                <div class="apt-day">{{ dayNum(apt.date) }}</div>
                <div class="apt-month">{{ monthName(apt.date) }}</div>
              </div>
              <div class="apt-details">
                <div class="fw-semibold" style="font-size:0.9rem">Dr. {{ apt.doctor_name }}</div>
                <div style="font-size:0.78rem; color:var(--text-muted)">{{ apt.department }}</div>
                <span class="slot-chip mt-1 d-inline-block">{{ apt.slot }}</span>
              </div>
              <div class="ms-auto d-flex flex-column align-items-end gap-2">
                <span class="status-badge badge-booked">booked</span>
                <button class="btn-danger-hms" style="padding:4px 10px; font-size:0.74rem" @click="cancelApt(apt.id)">Cancel</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Department detail modal -->
    <div v-if="deptModal" class="hms-modal-overlay" @click.self="deptModal = false">
      <div class="hms-modal">
        <div class="d-flex justify-content-between align-items-center mb-4">
          <h5 style="font-family:var(--font-display); margin:0">{{ selectedDept?.dep_name }}</h5>
          <button class="modal-close" @click="deptModal = false"><i class="bi bi-x-lg"></i></button>
        </div>
        <p style="font-size:0.88rem; color:var(--text-muted); margin-bottom:20px">{{ selectedDept?.description }}</p>
        <h6 style="font-size:0.9rem; font-weight:600; margin-bottom:12px">Doctors in this Department</h6>
        <div v-for="doc in deptDoctors" :key="doc.user_id" class="dept-doc-item">
          <div class="mini-avatar">{{ initials(doc.name) }}</div>
          <div>
            <div class="fw-semibold" style="font-size:0.88rem">{{ doc.name }}</div>
            <div style="font-size:0.76rem; color:var(--teal)">{{ doc.specialization }}</div>
          </div>
          <button class="btn-primary-hms ms-auto" style="padding:6px 14px; font-size:0.78rem" @click="deptModal = false; $router.push('/patient/book')">
            Book
          </button>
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
const appointments = ref([])
const departments = ref([])
const loading = ref(true)
const patientName = ref('Patient')
const deptModal = ref(false)
const selectedDept = ref(null)
const deptDoctors = ref([])

const upcomingApts = computed(() => appointments.value.filter(a => a.status === 'booked'))
const upcomingCount = computed(() => upcomingApts.value.length)
const completedCount = computed(() => appointments.value.filter(a => a.status === 'completed').length)

const dayNum = (d) => new Date(d).getDate()
const monthName = (d) => new Date(d).toLocaleString('en', { month: 'short' }).toUpperCase()
const initials = (n) => n?.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2) || '?'

const fetchData = async () => {
  try {
    const [aptsR, deptsR, patR] = await Promise.allSettled([
      axios.get('/api/appointment'),
      axios.get('/api/department'),
      axios.get(`/api/patient/${auth.user.id}`)
    ])
    if (aptsR.status === 'fulfilled') appointments.value = aptsR.value.data.data || []
    if (deptsR.status === 'fulfilled') departments.value = deptsR.value.data.data || []
    if (patR.status === 'fulfilled') patientName.value = patR.value.data.data?.name || 'Patient'
  } catch (e) {} finally { loading.value = false }
}

const cancelApt = async (id) => {
  if (!confirm('Cancel this appointment?')) return
  try { await axios.patch(`/api/appointment/${id}`, { status: 'cancelled' }); fetchData() } catch (e) {}
}

const viewDept = async (dept) => {
  selectedDept.value = dept
  try {
    const r = await axios.get('/api/doctor')
    deptDoctors.value = (r.data.data || []).filter(d => d.department_id === dept.id)
  } catch (e) { deptDoctors.value = [] }
  deptModal.value = true
}

onMounted(fetchData)
</script>

<style scoped>
.stat-value { font-family: var(--font-display); font-size: 2rem; font-weight: 700; color: var(--text-dark); }
.stat-label { font-size: 0.82rem; color: var(--text-muted); }
.card-header-hms { display: flex; align-items: center; justify-content: space-between; }
.card-header-hms h6 { font-family: var(--font-display); font-weight: 600; font-size: 1rem; margin: 0; }
.view-all { font-size: 0.8rem; color: var(--primary); text-decoration: none; font-weight: 500; }

.dept-list { padding: 8px 0; }
.dept-item { display: flex; align-items: center; gap: 12px; padding: 12px 20px; border-bottom: 1px solid var(--border); cursor: pointer; transition: background 0.15s; }
.dept-item:last-child { border-bottom: none; }
.dept-item:hover { background: var(--bg-main); }
.dept-icon-sm { width: 36px; height: 36px; background: linear-gradient(135deg, #ebf8ff, #e6fffa); border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 16px; color: var(--primary); flex-shrink: 0; }

.apt-card-item { display: flex; align-items: center; gap: 14px; padding: 14px 20px; border-bottom: 1px solid var(--border); }
.apt-card-item:last-child { border-bottom: none; }
.apt-date { text-align: center; min-width: 44px; background: linear-gradient(135deg, var(--primary), var(--primary-light)); color: white; border-radius: 10px; padding: 8px 6px; }
.apt-day { font-size: 1.3rem; font-weight: 700; font-family: var(--font-display); line-height: 1; }
.apt-month { font-size: 0.65rem; letter-spacing: 0.5px; }
.apt-details { flex: 1; }
.slot-chip { font-size: 0.72rem; background: #ebf8ff; color: #2b6cb0; padding: 2px 8px; border-radius: 4px; text-transform: capitalize; }

.dept-doc-item { display: flex; align-items: center; gap: 12px; padding: 10px 0; border-bottom: 1px solid var(--border); }
.dept-doc-item:last-child { border-bottom: none; }
.mini-avatar { width: 34px; height: 34px; border-radius: 8px; background: linear-gradient(135deg, var(--primary), var(--teal)); color: white; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.72rem; flex-shrink: 0; }
.modal-close { background: none; border: none; font-size: 16px; color: var(--text-muted); cursor: pointer; }
.empty-state { text-align: center; color: var(--text-muted); display: flex; flex-direction: column; align-items: center; gap: 8px; }
.empty-state i { font-size: 2.5rem; opacity: 0.3; }
</style>