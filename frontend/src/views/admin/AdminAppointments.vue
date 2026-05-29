<template>
  <DashboardLayout title="Appointments" subtitle="View and manage all appointments">
    <div class="row g-3 mb-4 fade-in-up">
      <div class="col-auto">
        <select v-model="filterStatus" class="hms-input" style="width:auto">
          <option value="">All Status</option>
          <option value="booked">Booked</option>
          <option value="completed">Completed</option>
          <option value="cancelled">Cancelled</option>
        </select>
      </div>
      <div class="col">
        <div class="input-with-icon">
          <i class="bi bi-search"></i>
          <input v-model="search" type="text" class="hms-input" placeholder="Search patient or doctor..." />
        </div>
      </div>
    </div>

    <div v-if="loading" class="text-center p-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="hms-card fade-in-up stagger-1">
      <div class="d-flex align-items-center justify-content-between p-4 pb-0">
        <h6 style="font-family:var(--font-display); font-weight:600; margin:0">
          All Appointments ({{ filtered.length }})
        </h6>
      </div>
      <div class="table-responsive">
        <table class="hms-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Patient</th>
              <th>Doctor</th>
              <th>Department</th>
              <th>Date & Slot</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="apt in filtered" :key="apt.id">
              <td><span style="font-size:0.78rem; color:var(--text-muted)">#{{ apt.id }}</span></td>
              <td><span class="fw-medium" style="font-size:0.88rem">{{ apt.patient_name }}</span></td>
              <td style="font-size:0.88rem">{{ apt.doctor_name }}</td>
              <td style="font-size:0.82rem; color:var(--text-muted)">{{ apt.department }}</td>
              <td>
                <div style="font-size:0.85rem">{{ apt.date }}</div>
                <span class="slot-chip">{{ apt.slot }}</span>
              </td>
              <td>
                <span class="status-badge" :class="statusClass(apt.status)">{{ apt.status }}</span>
              </td>
              <td>
                <select v-if="apt.status === 'booked'" class="hms-input" style="width:auto; padding:5px 10px; font-size:0.78rem"
                  @change="updateStatus(apt.id, $event.target.value)">
                  <option value="">Change...</option>
                  <option value="completed">Complete</option>
                  <option value="cancelled">Cancel</option>
                </select>
                <span v-else style="font-size:0.78rem; color:var(--text-muted)">—</span>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="filtered.length === 0" class="empty-state p-5">
          <i class="bi bi-calendar2-x"></i><p>No appointments found</p>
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
const search = ref('')

const statusClass = (s) => ({ booked: 'badge-booked', completed: 'badge-completed', cancelled: 'badge-cancelled' }[s] || '')

const filtered = computed(() => {
  let list = appointments.value
  if (filterStatus.value) list = list.filter(a => a.status === filterStatus.value)
  const q = search.value.toLowerCase()
  if (q) list = list.filter(a => a.patient_name?.toLowerCase().includes(q) || a.doctor_name?.toLowerCase().includes(q))
  return list
})

const fetchAppointments = async () => {
  try { const r = await axios.get('/api/appointment'); appointments.value = r.data.data || [] }
  catch (e) {} finally { loading.value = false }
}

const updateStatus = async (id, status) => {
  if (!status) return
  try { await axios.patch(`/api/appointment/${id}`, { status }); fetchAppointments() } catch (e) {}
}

onMounted(fetchAppointments)
</script>

<style scoped>
.slot-chip { font-size: 0.72rem; background: #ebf8ff; color: #2b6cb0; padding: 2px 8px; border-radius: 4px; text-transform: capitalize; }
.input-with-icon { position: relative; }
.input-with-icon > i { position: absolute; left: 14px; top: 50%; transform: translateY(-50%); color: var(--text-muted); pointer-events: none; }
.input-with-icon .hms-input { padding-left: 40px; }
.empty-state { text-align: center; color: var(--text-muted); }
.empty-state i { font-size: 3rem; display: block; margin-bottom: 8px; opacity: 0.3; }
</style>