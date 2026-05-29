<template>
  <DashboardLayout title="My Appointments" subtitle="View and manage your appointments">
    <div class="row g-3 mb-4 fade-in-up">
      <div class="col-auto">
        <select v-model="filterStatus" class="hms-input" style="width:auto">
          <option value="">All Status</option>
          <option value="booked">Booked</option>
          <option value="completed">Completed</option>
          <option value="cancelled">Cancelled</option>
        </select>
      </div>
      <div class="col ms-auto d-flex justify-content-end">
        <router-link to="/patient/book" class="btn-primary-hms text-decoration-none">
          <i class="bi bi-plus-lg"></i> Book Appointment
        </router-link>
      </div>
    </div>

    <div v-if="loading" class="text-center p-5">
      <div class="spinner-border text-primary"></div>
    </div>

    <div v-else class="row g-4">
      <div
        v-for="apt in filtered"
        :key="apt.id"
        class="col-md-6 col-xl-4 fade-in-up"
      >
        <div class="hms-card apt-card">
          <div class="apt-card-top">
            <div class="apt-date-block">
              <div class="apt-day">{{ dayNum(apt.date) }}</div>
              <div class="apt-month">{{ monthName(apt.date) }}</div>
            </div>
            <div class="apt-info">
              <div class="apt-doctor">Dr. {{ apt.doctor_name }}</div>
              <div class="apt-dept">{{ apt.department }}</div>
              <span class="slot-chip mt-1 d-inline-block text-capitalize">{{ apt.slot }}</span>
            </div>
            <span class="status-badge ms-auto align-self-start" :class="statusClass(apt.status)">
              {{ apt.status }}
            </span>
          </div>
          <div class="apt-card-footer">
            <span style="font-size:0.76rem; color:var(--text-muted)">#{{ apt.id }}</span>
            <button
              v-if="apt.status === 'booked'"
              class="btn-danger-hms ms-auto"
              style="padding:5px 14px; font-size:0.78rem"
              @click="cancelApt(apt.id)"
            >
              <i class="bi bi-x-circle me-1"></i>Cancel
            </button>
            <button
              v-if="apt.status === 'completed'"
              class="btn-outline-hms ms-auto"
              style="padding:5px 14px; font-size:0.78rem"
              @click="viewTreatment(apt)"
            >
              <i class="bi bi-file-medical me-1"></i>View Notes
            </button>
          </div>
        </div>
      </div>

      <div v-if="filtered.length === 0" class="col-12">
        <div class="hms-card empty-state p-5 text-center">
          <i class="bi bi-calendar2-x" style="font-size:3rem; opacity:0.3; display:block; margin-bottom:12px"></i>
          <p style="color:var(--text-muted)">No appointments found</p>
          <router-link to="/patient/book" class="btn-primary-hms text-decoration-none mt-2">
            Book Your First Appointment
          </router-link>
        </div>
      </div>
    </div>

    <!-- Treatment Notes Modal -->
    <div v-if="treatModal" class="hms-modal-overlay" @click.self="treatModal = false">
      <div class="hms-modal">
        <div class="d-flex justify-content-between align-items-center mb-4">
          <div>
            <h5 style="font-family:var(--font-display); margin:0">Visit Notes</h5>
            <div style="font-size:0.82rem; color:var(--text-muted)">
              Dr. {{ selectedApt?.doctor_name }} — {{ selectedApt?.date }}
            </div>
          </div>
          <button class="modal-close" @click="treatModal = false">
            <i class="bi bi-x-lg"></i>
          </button>
        </div>

        <div v-if="treatLoading" class="text-center p-4">
          <div class="spinner-border spinner-border-sm text-primary"></div>
        </div>
        <div v-else-if="!treatment" class="hms-alert hms-alert-info">
          No treatment notes recorded for this visit.
        </div>
        <div v-else class="treat-detail">
          <div class="treat-row" v-if="treatment.test_done">
            <div class="treat-label"><i class="bi bi-clipboard2-pulse"></i> Tests Done</div>
            <div class="treat-value">{{ treatment.test_done }}</div>
          </div>
          <div class="treat-row" v-if="treatment.diagnosis">
            <div class="treat-label"><i class="bi bi-activity"></i> Diagnosis</div>
            <div class="treat-value">{{ treatment.diagnosis }}</div>
          </div>
          <div class="treat-row" v-if="treatment.medicine">
            <div class="treat-label"><i class="bi bi-capsule"></i> Medicines</div>
            <div class="treat-value">{{ treatment.medicine }}</div>
          </div>
          <div class="treat-row" v-if="treatment.prescription">
            <div class="treat-label"><i class="bi bi-file-text"></i> Prescription</div>
            <div class="treat-value">{{ treatment.prescription }}</div>
          </div>
        </div>

        <div class="d-flex justify-content-end mt-4">
          <button class="btn-outline-hms" @click="treatModal = false">Close</button>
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
const filterStatus = ref('')
const treatModal = ref(false)
const selectedApt = ref(null)
const treatment = ref(null)
const treatLoading = ref(false)

const filtered = computed(() => {
  if (!filterStatus.value) return appointments.value
  return appointments.value.filter(a => a.status === filterStatus.value)
})

const statusClass = s => ({ booked: 'badge-booked', completed: 'badge-completed', cancelled: 'badge-cancelled' }[s] || '')
const dayNum   = d => new Date(d).getDate()
const monthName = d => new Date(d).toLocaleString('en', { month: 'short' }).toUpperCase()

const fetchAppointments = async () => {
  try {
    const r = await axios.get('/api/appointment')
    appointments.value = r.data.data || []
  } catch (e) {
    appointments.value = []
  } finally {
    loading.value = false
  }
}

const cancelApt = async id => {
  if (!confirm('Cancel this appointment?')) return
  try {
    await axios.patch(`/api/appointment/${id}`, { status: 'cancelled' })
    fetchAppointments()
  } catch (e) {}
}

const viewTreatment = async apt => {
  selectedApt.value = apt
  treatment.value = null
  treatLoading.value = true
  treatModal.value = true
  try {
    const r = await axios.get(`/api/treatment/${apt.id}`)
    treatment.value = r.data.data || null
  } catch (e) {
    treatment.value = null
  } finally {
    treatLoading.value = false
  }
}

onMounted(fetchAppointments)
</script>

<style scoped>
.apt-card { padding: 18px; transition: transform 0.2s; }
.apt-card:hover { transform: translateY(-2px); }
.apt-card-top { display: flex; align-items: flex-start; gap: 14px; margin-bottom: 14px; }
.apt-date-block {
  text-align: center;
  background: linear-gradient(135deg, var(--primary), var(--primary-light));
  color: white;
  border-radius: 10px;
  padding: 10px 8px;
  min-width: 48px;
  flex-shrink: 0;
}
.apt-day   { font-size: 1.4rem; font-weight: 700; font-family: var(--font-display); line-height: 1; }
.apt-month { font-size: 0.65rem; letter-spacing: 0.5px; margin-top: 2px; }
.apt-doctor { font-weight: 600; font-size: 0.92rem; }
.apt-dept   { font-size: 0.76rem; color: var(--text-muted); }
.slot-chip  { font-size: 0.72rem; background: #ebf8ff; color: #2b6cb0; padding: 2px 8px; border-radius: 4px; }
.apt-card-footer { display: flex; align-items: center; padding-top: 12px; border-top: 1px solid var(--border); }

.treat-detail { display: flex; flex-direction: column; gap: 12px; }
.treat-row { background: var(--bg-main); border-radius: 10px; padding: 14px; }
.treat-label { font-size: 0.78rem; font-weight: 600; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.4px; margin-bottom: 6px; display: flex; align-items: center; gap: 6px; }
.treat-label i { color: var(--primary); }
.treat-value { font-size: 0.88rem; color: var(--text-dark); line-height: 1.5; }
.modal-close { background: none; border: none; font-size: 16px; color: var(--text-muted); cursor: pointer; }
</style>