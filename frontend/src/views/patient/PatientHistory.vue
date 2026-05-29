<template>
  <DashboardLayout title="Medical History" subtitle="Your complete treatment records">
    <!-- Export button -->
    <div class="d-flex justify-content-between align-items-center mb-4 fade-in-up">
      <div style="font-size:0.85rem; color:var(--text-muted)">
        {{ completedApts.length }} completed visit(s)
      </div>
      <button class="btn-accent-hms" @click="exportCSV">
        <i class="bi bi-download"></i> Export CSV
      </button>
    </div>

    <div v-if="loading" class="text-center p-5">
      <div class="spinner-border text-primary"></div>
    </div>

    <div v-else-if="completedApts.length === 0" class="hms-card empty-state p-5 text-center fade-in-up">
      <i class="bi bi-file-earmark-medical" style="font-size:3rem; opacity:0.3; display:block; margin-bottom:12px"></i>
      <p style="color:var(--text-muted)">No completed visits yet.</p>
      <router-link to="/patient/book" class="btn-primary-hms text-decoration-none mt-2">
        Book an Appointment
      </router-link>
    </div>

    <div v-else class="row g-4 fade-in-up">
      <div
        v-for="apt in completedApts"
        :key="apt.id"
        class="col-12 col-lg-6"
      >
        <div class="hms-card history-card">
          <!-- Header -->
          <div class="history-card-header">
            <div class="history-date-block">
              <div class="hd-day">{{ dayNum(apt.date) }}</div>
              <div class="hd-month">{{ monthName(apt.date) }}</div>
            </div>
            <div class="flex-grow-1">
              <div class="history-doctor">Dr. {{ apt.doctor_name }}</div>
              <div class="history-dept">{{ apt.department }}</div>
            </div>
            <span class="slot-chip align-self-start text-capitalize">{{ apt.slot }}</span>
          </div>

          <!-- Treatment body -->
          <div class="history-body">
            <div v-if="treatments[apt.id] === undefined" class="text-center py-3">
              <div class="spinner-border spinner-border-sm text-primary"></div>
            </div>
            <div v-else-if="!treatments[apt.id]" class="no-treatment">
              <i class="bi bi-info-circle"></i> No treatment notes recorded.
            </div>
            <div v-else class="treatment-grid">
              <div class="tg-item" v-if="treatments[apt.id].test_done">
                <div class="tg-label"><i class="bi bi-clipboard2-pulse"></i> Tests</div>
                <div class="tg-val">{{ treatments[apt.id].test_done }}</div>
              </div>
              <div class="tg-item" v-if="treatments[apt.id].diagnosis">
                <div class="tg-label"><i class="bi bi-activity"></i> Diagnosis</div>
                <div class="tg-val">{{ treatments[apt.id].diagnosis }}</div>
              </div>
              <div class="tg-item" v-if="treatments[apt.id].medicine">
                <div class="tg-label"><i class="bi bi-capsule"></i> Medicines</div>
                <div class="tg-val">{{ treatments[apt.id].medicine }}</div>
              </div>
              <div class="tg-item full" v-if="treatments[apt.id].prescription">
                <div class="tg-label"><i class="bi bi-file-text"></i> Prescription</div>
                <div class="tg-val">{{ treatments[apt.id].prescription }}</div>
              </div>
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
import { useAuthStore } from '../../store/auth.js'
import axios from 'axios'

const loading = ref(true)
const completedApts = ref([])
const treatments = ref({}) // keyed by apt.id

const dayNum = d => new Date(d).getDate()
const monthName = d => new Date(d).toLocaleString('en', { month: 'short' }).toUpperCase()

const fetchData = async () => {
  try {
    const r = await axios.get('/api/appointment')
    completedApts.value = (r.data.data || []).filter(a => a.status === 'completed')

    // fetch treatment for each completed apt in parallel
    await Promise.all(
      completedApts.value.map(async apt => {
        try {
          const tr = await axios.get(`/api/treatment/${apt.id}`)
          treatments.value[apt.id] = tr.data.data || null
        } catch {
          treatments.value[apt.id] = null
        }
      })
    )
  } catch (e) {
    completedApts.value = []
  } finally {
    loading.value = false
  }
}

const exportCSV = () => {
  const rows = [
    ['Appointment ID', 'Doctor', 'Department', 'Date', 'Slot', 'Tests Done', 'Diagnosis', 'Medicine', 'Prescription']
  ]
  completedApts.value.forEach(apt => {
    const t = treatments.value[apt.id]
    rows.push([
      apt.id,
      apt.doctor_name,
      apt.department,
      apt.date,
      apt.slot,
      t?.test_done || '',
      t?.diagnosis || '',
      t?.medicine || '',
      t?.prescription || ''
    ])
  })
  const csv = rows.map(r => r.map(c => `"${c}"`).join(',')).join('\n')
  const blob = new Blob([csv], { type: 'text/csv' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = 'medical_history.csv'
  a.click()
  URL.revokeObjectURL(url)
}

onMounted(fetchData)
</script>

<style scoped>
.history-card { overflow: hidden; }
.history-card-header {
  display: flex; align-items: center; gap: 14px;
  padding: 16px 18px;
  background: linear-gradient(135deg, #f7fafc, #edf2f7);
  border-bottom: 1px solid var(--border);
}
.history-date-block {
  text-align: center;
  background: linear-gradient(135deg, var(--primary), var(--primary-light));
  color: white; border-radius: 10px; padding: 8px 10px; min-width: 48px; flex-shrink: 0;
}
.hd-day   { font-size: 1.3rem; font-weight: 700; font-family: var(--font-display); line-height: 1; }
.hd-month { font-size: 0.65rem; letter-spacing: 0.5px; }
.history-doctor { font-weight: 600; font-size: 0.92rem; }
.history-dept   { font-size: 0.76rem; color: var(--text-muted); }
.slot-chip { font-size: 0.72rem; background: #ebf8ff; color: #2b6cb0; padding: 3px 10px; border-radius: 20px; }

.history-body { padding: 16px 18px; }
.no-treatment { font-size: 0.82rem; color: var(--text-muted); display: flex; align-items: center; gap: 6px; }

.treatment-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.tg-item { background: var(--bg-main); border-radius: 8px; padding: 10px 12px; }
.tg-item.full { grid-column: 1 / -1; }
.tg-label { font-size: 0.72rem; font-weight: 600; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.4px; display: flex; align-items: center; gap: 5px; margin-bottom: 5px; }
.tg-label i { color: var(--primary); }
.tg-val { font-size: 0.85rem; color: var(--text-dark); line-height: 1.4; }
</style>