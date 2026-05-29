<template>
  <DashboardLayout title="My Patients" subtitle="View assigned patients and history">
    <div v-if="loading" class="text-center p-5"><div class="spinner-border text-primary"></div></div>
    <div v-else>
      <div class="row g-4">
        <div v-for="p in patients" :key="p.patient_id" class="col-md-6 col-xl-4 fade-in-up">
          <div class="hms-card patient-card">
            <div class="patient-header">
              <div class="patient-avatar">{{ initials(p.patient_name) }}</div>
              <div>
                <div class="patient-name">{{ p.patient_name }}</div>
                <div class="patient-apt">{{ p.date }} — <span class="text-capitalize">{{ p.slot }}</span></div>
              </div>
              <span class="status-badge ms-auto" :class="statusClass(p.status)">{{ p.status }}</span>
            </div>
            <button class="btn-outline-hms w-100 mt-3" style="font-size:0.82rem" @click="viewHistory(p)">
              <i class="bi bi-file-medical me-1"></i> View History
            </button>
          </div>
        </div>
        <div v-if="patients.length === 0" class="col-12">
          <div class="hms-card empty-state p-5">
            <i class="bi bi-people"></i>
            <p>No patients assigned yet</p>
          </div>
        </div>
      </div>
    </div>

    <!-- History Modal -->
    <div v-if="histModal" class="hms-modal-overlay" @click.self="histModal = false">
      <div class="hms-modal" style="max-width:580px">
        <div class="d-flex justify-content-between align-items-center mb-4">
          <div>
            <h5 style="font-family:var(--font-display); margin:0">Patient History</h5>
            <div style="font-size:0.82rem; color:var(--text-muted)">{{ selectedPatient?.patient_name }}</div>
          </div>
          <button class="modal-close" @click="histModal = false"><i class="bi bi-x-lg"></i></button>
        </div>
        <div v-if="history.length === 0" class="empty-state py-4">
          <i class="bi bi-file-earmark-x"></i>
          <p>No treatment history</p>
        </div>
        <div v-else class="history-list">
          <div v-for="h in history" :key="h.appointment_id" class="history-item">
            <div class="history-header">
              <span class="fw-semibold" style="font-size:0.85rem">Appointment #{{ h.appointment_id }}</span>
            </div>
            <div class="history-body">
              <div class="hist-row" v-if="h.test_done"><span>Tests:</span> {{ h.test_done }}</div>
              <div class="hist-row" v-if="h.diagnosis"><span>Diagnosis:</span> {{ h.diagnosis }}</div>
              <div class="hist-row" v-if="h.medicine"><span>Medicines:</span> {{ h.medicine }}</div>
              <div class="hist-row" v-if="h.prescription"><span>Prescription:</span> {{ h.prescription }}</div>
            </div>
          </div>
        </div>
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
const histModal = ref(false)
const selectedPatient = ref(null)
const history = ref([])

const patients = computed(() => {
  const seen = new Set()
  return appointments.value.filter(a => {
    if (seen.has(a.patient_id)) return false
    seen.add(a.patient_id)
    return true
  })
})

const initials = (n) => n?.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2) || '?'
const statusClass = (s) => ({ booked: 'badge-booked', completed: 'badge-completed', cancelled: 'badge-cancelled' }[s] || '')

const fetchAppointments = async () => {
  try { const r = await axios.get('/api/appointment'); appointments.value = r.data.data || [] }
  catch (e) {} finally { loading.value = false }
}

const viewHistory = async (patient) => {
  selectedPatient.value = patient
  history.value = []
  const patientApts = appointments.value.filter(a => a.patient_id === patient.patient_id)
  const results = await Promise.allSettled(patientApts.map(a => axios.get(`/api/treatment/${a.id}`)))
  history.value = results.filter(r => r.status === 'fulfilled' && r.value.data.data).map(r => r.value.data.data)
  histModal.value = true
}

onMounted(fetchAppointments)
</script>

<style scoped>
.patient-card { padding: 18px; }
.patient-header { display: flex; align-items: center; gap: 12px; }
.patient-avatar { width: 44px; height: 44px; border-radius: 10px; background: linear-gradient(135deg, var(--primary), var(--teal)); color: white; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.9rem; flex-shrink: 0; }
.patient-name { font-weight: 600; font-size: 0.9rem; }
.patient-apt { font-size: 0.76rem; color: var(--text-muted); }
.modal-close { background: none; border: none; font-size: 16px; color: var(--text-muted); cursor: pointer; }
.history-list { display: flex; flex-direction: column; gap: 12px; }
.history-item { background: var(--bg-main); border-radius: 10px; overflow: hidden; }
.history-header { background: var(--primary); color: white; padding: 10px 14px; font-size: 0.82rem; }
.history-body { padding: 12px 14px; }
.hist-row { font-size: 0.82rem; padding: 4px 0; border-bottom: 1px solid var(--border); }
.hist-row:last-child { border-bottom: none; }
.hist-row span { font-weight: 600; color: var(--text-muted); margin-right: 6px; }
.empty-state { text-align: center; color: var(--text-muted); }
.empty-state i { font-size: 2.5rem; display: block; margin-bottom: 8px; opacity: 0.3; }
</style>