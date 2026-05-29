<template>
  <DashboardLayout title="Doctor Dashboard" subtitle="Your daily overview" :name="docName">
    <!-- Stats -->
    <div class="row g-4 mb-4">
      <div class="col-sm-4 fade-in-up stagger-1">
        <div class="stat-card blue">
          <div class="stat-icon" style="background:#ebf8ff; color:#2b6cb0"><i class="bi bi-calendar2-check"></i></div>
          <div class="stat-value">{{ todayAppointments.length }}</div>
          <div class="stat-label">Today's Appointments</div>
        </div>
      </div>
      <div class="col-sm-4 fade-in-up stagger-2">
        <div class="stat-card teal">
          <div class="stat-icon" style="background:#e6fffa; color:#276749"><i class="bi bi-people"></i></div>
          <div class="stat-value">{{ patients.length }}</div>
          <div class="stat-label">Assigned Patients</div>
        </div>
      </div>
      <div class="col-sm-4 fade-in-up stagger-3">
        <div class="stat-card warm">
          <div class="stat-icon" style="background:#fffbeb; color:#b7791f"><i class="bi bi-check2-all"></i></div>
          <div class="stat-value">{{ completedCount }}</div>
          <div class="stat-label">Completed</div>
        </div>
      </div>
    </div>

    <div class="row g-4">
      <!-- Upcoming Appointments -->
      <div class="col-lg-8 fade-in-up stagger-2">
        <div class="hms-card">
          <div class="card-header-hms p-4 pb-0">
            <h6>Upcoming Appointments</h6>
            <router-link to="/doctor/appointments" class="view-all">View All <i class="bi bi-arrow-right"></i></router-link>
          </div>
          <div v-if="loading" class="text-center p-4"><div class="spinner-border spinner-border-sm text-primary"></div></div>
          <div v-else-if="upcomingAppointments.length === 0" class="empty-state p-5">
            <i class="bi bi-calendar2"></i><p>No upcoming appointments</p>
          </div>
          <div v-else class="table-responsive">
            <table class="hms-table">
              <thead><tr><th>#</th><th>Patient</th><th>Date</th><th>Slot</th><th>Status</th><th>Actions</th></tr></thead>
              <tbody>
                <tr v-for="apt in upcomingAppointments.slice(0, 5)" :key="apt.id">
                  <td><span style="font-size:0.78rem; color:var(--text-muted)">#{{ apt.id }}</span></td>
                  <td><span class="fw-medium" style="font-size:0.88rem">{{ apt.patient_name }}</span></td>
                  <td style="font-size:0.85rem">{{ apt.date }}</td>
                  <td><span class="slot-chip">{{ apt.slot }}</span></td>
                  <td><span class="status-badge" :class="statusClass(apt.status)">{{ apt.status }}</span></td>
                  <td>
                    <div class="d-flex gap-1">
                      <button v-if="apt.status === 'booked'" class="btn-accent-hms" style="padding:4px 10px; font-size:0.76rem" @click="markComplete(apt.id)">
                        Complete
                      </button>
                      <button v-if="apt.status === 'booked'" class="btn-danger-hms" style="padding:4px 10px; font-size:0.76rem" @click="cancelApt(apt.id)">
                        Cancel
                      </button>
                      <button class="btn-outline-hms" style="padding:4px 10px; font-size:0.76rem" @click="openTreatment(apt)">
                        Notes
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- Patients List -->
      <div class="col-lg-4 fade-in-up stagger-3">
        <div class="hms-card">
          <div class="card-header-hms p-4 pb-0">
            <h6>My Patients</h6>
          </div>
          <div class="patients-list p-3">
            <div v-for="p in patients.slice(0,6)" :key="p.id" class="patient-item">
              <div class="mini-avatar">{{ initials(p.patient_name) }}</div>
              <div>
                <div class="fw-medium" style="font-size:0.85rem">{{ p.patient_name }}</div>
                <div style="font-size:0.76rem; color:var(--text-muted)">{{ p.date }}</div>
              </div>
              <span class="status-badge ms-auto" :class="statusClass(p.status)">{{ p.status }}</span>
            </div>
            <div v-if="patients.length === 0" class="empty-state pt-3 pb-2">
              <i class="bi bi-people"></i><p>No patients yet</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Treatment Modal -->
    <div v-if="treatmentModal" class="hms-modal-overlay" @click.self="treatmentModal = false">
      <div class="hms-modal">
        <div class="d-flex justify-content-between align-items-center mb-4">
          <div>
            <h5 style="font-family:var(--font-display); margin:0">Treatment Notes</h5>
            <div style="font-size:0.82rem; color:var(--text-muted)">Appointment #{{ selectedApt?.id }} — {{ selectedApt?.patient_name }}</div>
          </div>
          <button class="modal-close" @click="treatmentModal = false"><i class="bi bi-x-lg"></i></button>
        </div>
        <div v-if="treatErr" class="hms-alert hms-alert-error">{{ treatErr }}</div>
        <div v-if="treatOk" class="hms-alert hms-alert-success">{{ treatOk }}</div>
        <form @submit.prevent="saveTreatment">
          <div class="row g-3">
            <div class="col-md-6">
              <label class="hms-label">Tests Done</label>
              <input v-model="treatForm.test_done" type="text" class="hms-input" placeholder="ECG, Blood test..." />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Medicines</label>
              <input v-model="treatForm.medicine" type="text" class="hms-input" placeholder="Paracetamol 500mg..." />
            </div>
            <div class="col-12">
              <label class="hms-label">Diagnosis</label>
              <textarea v-model="treatForm.diagnosis" class="hms-input" rows="3" style="height:auto" placeholder="Diagnosis details..."></textarea>
            </div>
            <div class="col-12">
              <label class="hms-label">Prescription</label>
              <textarea v-model="treatForm.prescription" class="hms-input" rows="3" style="height:auto" placeholder="Prescription instructions..."></textarea>
            </div>
          </div>
          <div class="d-flex gap-2 mt-4 justify-content-end">
            <button type="button" class="btn-outline-hms" @click="treatmentModal = false">Close</button>
            <button type="submit" class="btn-primary-hms" :disabled="savingTreat">
              <span v-if="savingTreat" class="spinner-border spinner-border-sm me-1"></span>
              Save Notes
            </button>
          </div>
        </form>
      </div>
    </div>
  </DashboardLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import DashboardLayout from '../../components/DashboardLayout.vue'
import axios from 'axios'

const appointments = ref([])
const loading = ref(true)
const docName = ref('Doctor')
const treatmentModal = ref(false)
const selectedApt = ref(null)
const treatErr = ref(''), treatOk = ref('')
const savingTreat = ref(false)
const treatForm = ref({ test_done: '', medicine: '', diagnosis: '', prescription: '' })

const upcomingAppointments = computed(() => appointments.value.filter(a => a.status === 'booked'))
const todayAppointments = computed(() => {
  const today = new Date().toISOString().split('T')[0]
  return appointments.value.filter(a => a.date === today)
})
const completedCount = computed(() => appointments.value.filter(a => a.status === 'completed').length)
const patients = computed(() => {
  const seen = new Set()
  return appointments.value.filter(a => { if (seen.has(a.patient_id)) return false; seen.add(a.patient_id); return true })
})

const statusClass = (s) => ({ booked: 'badge-booked', completed: 'badge-completed', cancelled: 'badge-cancelled' }[s] || '')
const initials = (n) => n?.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2) || '?'

const fetchAppointments = async () => {
  try { const r = await axios.get('/api/appointment'); appointments.value = r.data.data || [] }
  catch (e) {} finally { loading.value = false }
}

const markComplete = async (id) => {
  try { await axios.patch(`/api/appointment/${id}`, { status: 'completed' }); fetchAppointments() } catch (e) {}
}
const cancelApt = async (id) => {
  try { await axios.patch(`/api/appointment/${id}`, { status: 'cancelled' }); fetchAppointments() } catch (e) {}
}

const openTreatment = async (apt) => {
  selectedApt.value = apt; treatErr.value = ''; treatOk.value = ''
  treatForm.value = { test_done: '', medicine: '', diagnosis: '', prescription: '', appointment_id: apt.id }
  try {
    const r = await axios.get(`/api/treatment/${apt.id}`)
    if (r.data.data) {
      const d = r.data.data
      treatForm.value = { ...d, appointment_id: apt.id }
    }
  } catch (e) {}
  treatmentModal.value = true
}

const saveTreatment = async () => {
  savingTreat.value = true; treatErr.value = ''; treatOk.value = ''
  try {
    try {
      await axios.post('/api/treatment', { ...treatForm.value })
    } catch (e) {
      if (e.response?.status === 400) {
        await axios.patch(`/api/treatment/${treatForm.value.appointment_id}`, treatForm.value)
      } else throw e
    }
    treatOk.value = 'Saved successfully!'
    setTimeout(() => { treatmentModal.value = false }, 1200)
  } catch (e) { treatErr.value = e.response?.data?.error || 'Error saving' }
  finally { savingTreat.value = false }
}

onMounted(fetchAppointments)
</script>

<style scoped>
.stat-value { font-family: var(--font-display); font-size: 2rem; font-weight: 700; color: var(--text-dark); }
.stat-label { font-size: 0.82rem; color: var(--text-muted); font-weight: 500; }
.card-header-hms { display: flex; align-items: center; justify-content: space-between; }
.card-header-hms h6 { font-family: var(--font-display); font-weight: 600; font-size: 1rem; margin: 0; }
.view-all { font-size: 0.8rem; color: var(--primary); text-decoration: none; font-weight: 500; }
.slot-chip { font-size: 0.72rem; background: #ebf8ff; color: #2b6cb0; padding: 2px 8px; border-radius: 4px; text-transform: capitalize; }
.patients-list { display: flex; flex-direction: column; gap: 2px; }
.patient-item { display: flex; align-items: center; gap: 10px; padding: 8px 4px; border-bottom: 1px solid var(--border); }
.patient-item:last-child { border-bottom: none; }
.mini-avatar { width: 32px; height: 32px; border-radius: 8px; background: linear-gradient(135deg, var(--primary), var(--teal)); color: white; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.7rem; flex-shrink: 0; }
.empty-state { text-align: center; color: var(--text-muted); }
.empty-state i { font-size: 2.5rem; display: block; margin-bottom: 8px; opacity: 0.3; }
.modal-close { background: none; border: none; font-size: 16px; color: var(--text-muted); cursor: pointer; }
</style>