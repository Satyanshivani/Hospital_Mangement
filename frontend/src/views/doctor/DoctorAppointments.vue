<template>
  <DashboardLayout title="My Appointments" subtitle="Manage your schedule">
    <div class="row g-3 mb-4">
      <div class="col-auto">
        <select v-model="filterStatus" class="hms-input" style="width:auto">
          <option value="">All Status</option>
          <option value="booked">Booked</option>
          <option value="completed">Completed</option>
          <option value="cancelled">Cancelled</option>
        </select>
      </div>
    </div>

    <div v-if="loading" class="text-center p-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="hms-card">
      <div class="d-flex align-items-center justify-content-between p-4 pb-2">
        <h6 style="font-family:var(--font-display); font-weight:600; margin:0">Appointments ({{ filtered.length }})</h6>
      </div>
      <div class="table-responsive">
        <table class="hms-table">
          <thead><tr><th>ID</th><th>Patient</th><th>Date</th><th>Slot</th><th>Status</th><th>Actions</th></tr></thead>
          <tbody>
            <tr v-for="apt in filtered" :key="apt.id">
              <td><span style="font-size:0.78rem; color:var(--text-muted)">#{{ apt.id }}</span></td>
              <td><span class="fw-medium" style="font-size:0.88rem">{{ apt.patient_name }}</span></td>
              <td style="font-size:0.85rem">{{ apt.date }}</td>
              <td><span class="slot-chip">{{ apt.slot }}</span></td>
              <td><span class="status-badge" :class="statusClass(apt.status)">{{ apt.status }}</span></td>
              <td>
                <div class="d-flex gap-2 flex-wrap">
                  <button v-if="apt.status === 'booked'" class="btn-accent-hms" style="padding:5px 12px; font-size:0.78rem" @click="updateStatus(apt.id, 'completed')">
                    <i class="bi bi-check2"></i> Complete
                  </button>
                  <button v-if="apt.status === 'booked'" class="btn-danger-hms" style="padding:5px 12px; font-size:0.78rem" @click="updateStatus(apt.id, 'cancelled')">
                    Cancel
                  </button>
                  <button class="btn-outline-hms" style="padding:5px 12px; font-size:0.78rem" @click="openTreatment(apt)">
                    <i class="bi bi-file-medical"></i> History
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="filtered.length === 0" class="empty-state p-5">
          <i class="bi bi-calendar2-x"></i><p>No appointments</p>
        </div>
      </div>
    </div>

    <!-- Treatment Modal reused -->
    <div v-if="treatmentModal" class="hms-modal-overlay" @click.self="treatmentModal = false">
      <div class="hms-modal">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <div>
            <h5 style="font-family:var(--font-display); margin:0">Patient History</h5>
            <div style="font-size:0.82rem; color:var(--text-muted)">{{ selectedApt?.patient_name }} — #{{ selectedApt?.id }}</div>
          </div>
          <button class="modal-close" @click="treatmentModal = false"><i class="bi bi-x-lg"></i></button>
        </div>
        <div v-if="treatErr" class="hms-alert hms-alert-error">{{ treatErr }}</div>
        <div v-if="treatOk" class="hms-alert hms-alert-success">{{ treatOk }}</div>
        <form @submit.prevent="saveTreatment">
          <div class="row g-3">
            <div class="col-md-6">
              <label class="hms-label">Tests Done</label>
              <input v-model="treatForm.test_done" type="text" class="hms-input" />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Medicine</label>
              <input v-model="treatForm.medicine" type="text" class="hms-input" />
            </div>
            <div class="col-12">
              <label class="hms-label">Diagnosis</label>
              <textarea v-model="treatForm.diagnosis" class="hms-input" rows="3" style="height:auto"></textarea>
            </div>
            <div class="col-12">
              <label class="hms-label">Prescription</label>
              <textarea v-model="treatForm.prescription" class="hms-input" rows="3" style="height:auto"></textarea>
            </div>
          </div>
          <div class="d-flex gap-2 mt-4 justify-content-end">
            <button type="button" class="btn-outline-hms" @click="treatmentModal = false">Close</button>
            <button type="submit" class="btn-primary-hms" :disabled="savingTreat">
              <span v-if="savingTreat" class="spinner-border spinner-border-sm me-1"></span>
              Save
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
const filterStatus = ref('')
const treatmentModal = ref(false)
const selectedApt = ref(null)
const treatErr = ref(''), treatOk = ref('')
const savingTreat = ref(false)
const treatForm = ref({})

const filtered = computed(() => {
  if (!filterStatus.value) return appointments.value
  return appointments.value.filter(a => a.status === filterStatus.value)
})
const statusClass = (s) => ({ booked: 'badge-booked', completed: 'badge-completed', cancelled: 'badge-cancelled' }[s] || '')

const fetchAppointments = async () => {
  try { const r = await axios.get('/api/appointment'); appointments.value = r.data.data || [] }
  catch (e) {} finally { loading.value = false }
}

const updateStatus = async (id, status) => {
  try { await axios.patch(`/api/appointment/${id}`, { status }); fetchAppointments() } catch (e) {}
}

const openTreatment = async (apt) => {
  selectedApt.value = apt; treatErr.value = ''; treatOk.value = ''
  treatForm.value = { test_done: '', medicine: '', diagnosis: '', prescription: '', appointment_id: apt.id }
  try {
    const r = await axios.get(`/api/treatment/${apt.id}`)
    if (r.data.data) treatForm.value = { ...r.data.data, appointment_id: apt.id }
  } catch (e) {}
  treatmentModal.value = true
}

const saveTreatment = async () => {
  savingTreat.value = true; treatErr.value = ''; treatOk.value = ''
  try {
    try { await axios.post('/api/treatment', { ...treatForm.value }) }
    catch (e) {
      if (e.response?.status === 400) await axios.patch(`/api/treatment/${treatForm.value.appointment_id}`, treatForm.value)
      else throw e
    }
    treatOk.value = 'Saved!'
    setTimeout(() => { treatmentModal.value = false }, 1000)
  } catch (e) { treatErr.value = e.response?.data?.error || 'Error' }
  finally { savingTreat.value = false }
}

onMounted(fetchAppointments)
</script>

<style scoped>
.slot-chip { font-size: 0.72rem; background: #ebf8ff; color: #2b6cb0; padding: 2px 8px; border-radius: 4px; text-transform: capitalize; }
.empty-state { text-align: center; color: var(--text-muted); }
.empty-state i { font-size: 3rem; display: block; margin-bottom: 8px; opacity: 0.3; }
.modal-close { background: none; border: none; font-size: 16px; color: var(--text-muted); cursor: pointer; }
</style>