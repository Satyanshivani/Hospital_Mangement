<template>
  <DashboardLayout title="Admin Dashboard" subtitle="Hospital Management Overview" :name="userName">
    <!-- Stats Row -->
    <div class="row g-4 mb-4">
      <div class="col-sm-6 col-xl-3 fade-in-up stagger-1">
        <div class="stat-card blue">
          <div class="stat-icon" style="background:#ebf8ff; color:#2b6cb0">
            <i class="bi bi-person-badge"></i>
          </div>
          <div class="stat-value">{{ stats.doctors }}</div>
          <div class="stat-label">Total Doctors</div>
          <div class="stat-trend"><i class="bi bi-arrow-up-right text-success"></i> Active</div>
        </div>
      </div>
      <div class="col-sm-6 col-xl-3 fade-in-up stagger-2">
        <div class="stat-card teal">
          <div class="stat-icon" style="background:#e6fffa; color:#276749">
            <i class="bi bi-people"></i>
          </div>
          <div class="stat-value">{{ stats.patients }}</div>
          <div class="stat-label">Total Patients</div>
          <div class="stat-trend"><i class="bi bi-arrow-up-right text-success"></i> Registered</div>
        </div>
      </div>
      <div class="col-sm-6 col-xl-3 fade-in-up stagger-3">
        <div class="stat-card warm">
          <div class="stat-icon" style="background:#fffbeb; color:#b7791f">
            <i class="bi bi-calendar2-check"></i>
          </div>
          <div class="stat-value">{{ stats.appointments }}</div>
          <div class="stat-label">Appointments</div>
          <div class="stat-trend"><i class="bi bi-clock text-warning"></i> This month</div>
        </div>
      </div>
      <div class="col-sm-6 col-xl-3 fade-in-up stagger-4">
        <div class="stat-card red">
          <div class="stat-icon" style="background:#fff5f5; color:#c53030">
            <i class="bi bi-building"></i>
          </div>
          <div class="stat-value">{{ stats.departments }}</div>
          <div class="stat-label">Departments</div>
          <div class="stat-trend"><i class="bi bi-check2-circle text-success"></i> Operational</div>
        </div>
      </div>
    </div>

    <!-- Search Bar -->
    <div class="hms-card p-3 mb-4 fade-in-up stagger-2">
      <div class="d-flex gap-3 align-items-center">
        <div class="flex-grow-1 input-with-icon">
          <i class="bi bi-search"></i>
          <input v-model="searchQuery" @keyup.enter="performSearch" type="text" class="hms-input" placeholder="Search doctors, patients, departments..." />
        </div>
        <button class="btn-primary-hms" @click="performSearch">
          <i class="bi bi-search"></i> Search
        </button>
      </div>
      <div v-if="searchResults.length" class="search-results mt-3">
        <div v-for="r in searchResults" :key="r.id || r.user_id" class="search-result-item">
          <i class="bi" :class="r.type === 'doctor' ? 'bi-person-badge' : 'bi-person'"></i>
          <div>
            <div class="fw-semibold" style="font-size:0.88rem">{{ r.name }}</div>
            <div style="font-size:0.78rem; color:var(--text-muted)">{{ r.specialization || r.email }}</div>
          </div>
          <span class="ms-auto status-badge" :class="r.type === 'doctor' ? 'badge-booked' : 'badge-completed'">
            {{ r.type }}
          </span>
        </div>
      </div>
    </div>

    <!-- Quick Actions -->
    <div class="row g-4">
      <!-- Recent Appointments -->
      <div class="col-lg-8 fade-in-up stagger-3">
        <div class="hms-card">
          <div class="card-header-hms">
            <h6>Recent Appointments</h6>
            <router-link to="/admin/appointments" class="view-all">View All <i class="bi bi-arrow-right"></i></router-link>
          </div>
          <div v-if="loadingAppts" class="text-center p-4">
            <div class="spinner-border text-primary spinner-border-sm"></div>
          </div>
          <div v-else-if="appointments.length === 0" class="empty-state">
            <i class="bi bi-calendar2-x"></i>
            <p>No appointments found</p>
          </div>
          <div v-else class="table-responsive">
            <table class="hms-table">
              <thead>
                <tr>
                  <th>#</th>
                  <th>Patient</th>
                  <th>Doctor</th>
                  <th>Date</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="apt in appointments.slice(0,6)" :key="apt.id">
                  <td><span style="font-size:0.8rem; color:var(--text-muted)">#{{ apt.id }}</span></td>
                  <td><span class="fw-medium">{{ apt.patient_name }}</span></td>
                  <td>{{ apt.doctor_name }}</td>
                  <td>{{ apt.date }} <span class="slot-badge">{{ apt.slot }}</span></td>
                  <td>
                    <span class="status-badge" :class="statusClass(apt.status)">{{ apt.status }}</span>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- Quick Links -->
      <div class="col-lg-4 fade-in-up stagger-4">
        <div class="hms-card p-0 overflow-hidden">
          <div class="card-header-hms">
            <h6>Quick Actions</h6>
          </div>
          <div class="quick-actions">
            <router-link to="/admin/doctors" class="quick-action-item">
              <div class="qa-icon" style="background:#ebf8ff; color:#2b6cb0"><i class="bi bi-person-plus"></i></div>
              <div>
                <div class="qa-title">Add Doctor</div>
                <div class="qa-sub">Register new doctor</div>
              </div>
              <i class="bi bi-chevron-right ms-auto"></i>
            </router-link>
            <router-link to="/admin/departments" class="quick-action-item">
              <div class="qa-icon" style="background:#e6fffa; color:#276749"><i class="bi bi-building-add"></i></div>
              <div>
                <div class="qa-title">Add Department</div>
                <div class="qa-sub">Create new department</div>
              </div>
              <i class="bi bi-chevron-right ms-auto"></i>
            </router-link>
            <router-link to="/admin/patients" class="quick-action-item">
              <div class="qa-icon" style="background:#fffbeb; color:#b7791f"><i class="bi bi-people"></i></div>
              <div>
                <div class="qa-title">View Patients</div>
                <div class="qa-sub">Manage patient records</div>
              </div>
              <i class="bi bi-chevron-right ms-auto"></i>
            </router-link>
            <router-link to="/admin/appointments" class="quick-action-item">
              <div class="qa-icon" style="background:#fff5f5; color:#c53030"><i class="bi bi-calendar2-check"></i></div>
              <div>
                <div class="qa-title">Appointments</div>
                <div class="qa-sub">View all appointments</div>
              </div>
              <i class="bi bi-chevron-right ms-auto"></i>
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import DashboardLayout from '../../components/DashboardLayout.vue'
import axios from 'axios'

const userName = ref('Admin')
const stats = ref({ doctors: 0, patients: 0, appointments: 0, departments: 0 })
const appointments = ref([])
const loadingAppts = ref(true)
const searchQuery = ref('')
const searchResults = ref([])

const statusClass = (s) => ({ booked: 'badge-booked', completed: 'badge-completed', cancelled: 'badge-cancelled' }[s] || '')

const fetchData = async () => {
  try {
    const [docsRes, patientsRes, apptRes, deptRes] = await Promise.allSettled([
      axios.get('/api/doctor'),
      axios.get('/api/patient'),
      axios.get('/api/appointment'),
      axios.get('/api/department')
    ])
    if (docsRes.status === 'fulfilled') stats.value.doctors = docsRes.value.data.data?.length || 0
    if (patientsRes.status === 'fulfilled') stats.value.patients = patientsRes.value.data.data?.length || 0
    if (apptRes.status === 'fulfilled') { appointments.value = apptRes.value.data.data || []; stats.value.appointments = appointments.value.length }
    if (deptRes.status === 'fulfilled') stats.value.departments = deptRes.value.data.data?.length || 0
  } catch (e) {} finally { loadingAppts.value = false }
}

const performSearch = async () => {
  if (!searchQuery.value.trim()) { searchResults.value = []; return }
  try {
    const q = searchQuery.value.toLowerCase()
    const [docsRes, patientsRes] = await Promise.allSettled([axios.get('/api/doctor'), axios.get('/api/patient')])
    const results = []
    if (docsRes.status === 'fulfilled') {
      docsRes.value.data.data?.filter(d => d.name?.toLowerCase().includes(q) || d.specialization?.toLowerCase().includes(q))
        .forEach(d => results.push({ ...d, type: 'doctor' }))
    }
    if (patientsRes.status === 'fulfilled') {
      patientsRes.value.data.data?.filter(p => p.name?.toLowerCase().includes(q) || p.email?.toLowerCase().includes(q))
        .forEach(p => results.push({ ...p, type: 'patient' }))
    }
    searchResults.value = results.slice(0, 8)
  } catch (e) {}
}

onMounted(fetchData)
</script>

<style scoped>
.stat-value { font-family: var(--font-display); font-size: 2rem; font-weight: 700; color: var(--text-dark); }
.stat-label { font-size: 0.82rem; color: var(--text-muted); font-weight: 500; margin-top: 2px; }
.stat-trend { font-size: 0.78rem; color: var(--text-muted); margin-top: 6px; }

.card-header-hms {
  display: flex; align-items: center; justify-content: space-between;
  padding: 18px 20px 0;
}
.card-header-hms h6 { font-family: var(--font-display); font-weight: 600; font-size: 1rem; margin: 0; }
.view-all { font-size: 0.8rem; color: var(--primary); text-decoration: none; font-weight: 500; }
.view-all:hover { text-decoration: underline; }

.hms-table { padding: 0 8px; }
.slot-badge { font-size: 0.72rem; background: var(--bg-main); padding: 2px 6px; border-radius: 4px; margin-left: 4px; color: var(--text-muted); }

.empty-state { text-align: center; padding: 40px; color: var(--text-muted); }
.empty-state i { font-size: 2.5rem; display: block; margin-bottom: 8px; opacity: 0.4; }

.quick-actions { padding: 8px 0; }
.quick-action-item {
  display: flex; align-items: center; gap: 14px;
  padding: 14px 20px;
  text-decoration: none;
  color: var(--text-dark);
  border-bottom: 1px solid var(--border);
  transition: background 0.15s;
}
.quick-action-item:last-child { border-bottom: none; }
.quick-action-item:hover { background: var(--bg-main); }
.qa-icon { width: 38px; height: 38px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 16px; }
.qa-title { font-size: 0.88rem; font-weight: 600; }
.qa-sub { font-size: 0.76rem; color: var(--text-muted); }

.input-with-icon { position: relative; }
.input-with-icon > i { position: absolute; left: 14px; top: 50%; transform: translateY(-50%); color: var(--text-muted); pointer-events: none; }
.input-with-icon .hms-input { padding-left: 40px; }

.search-results { border-top: 1px solid var(--border); padding-top: 12px; }
.search-result-item {
  display: flex; align-items: center; gap: 12px;
  padding: 10px 4px; border-bottom: 1px solid var(--border);
}
.search-result-item:last-child { border-bottom: none; }
.search-result-item > i { color: var(--primary); font-size: 18px; }
</style>