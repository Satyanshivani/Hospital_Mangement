<template>
  <DashboardLayout title="My Availability" subtitle="Set your schedule for the next 7 days">
    <div class="hms-card p-4 fade-in-up" style="max-width: 700px">
      <h6 style="font-family:var(--font-display); font-size:1.1rem; margin-bottom:20px">Weekly Schedule</h6>
      <p style="font-size:0.85rem; color:var(--text-muted); margin-bottom:24px">
        Set your availability for morning (8:00 AM – 12:00 PM) and afternoon (4:00 PM – 9:00 PM) slots.
      </p>

      <div v-if="loading" class="text-center p-4"><div class="spinner-border spinner-border-sm text-primary"></div></div>
      <div v-else>
        <div v-for="(day, key) in schedule" :key="key" class="day-row">
          <div class="day-label">{{ dayLabel(key) }}</div>
          <div class="slots">
            <button class="slot-btn morning" :class="{ active: day.morning }" @click="day.morning = !day.morning">
              <i class="bi bi-sunrise"></i>
              Morning
            </button>
            <button class="slot-btn afternoon" :class="{ active: day.afternoon }" @click="day.afternoon = !day.afternoon">
              <i class="bi bi-sunset"></i>
              Afternoon
            </button>
          </div>
        </div>

        <div v-if="msg" class="hms-alert mt-4" :class="msgType === 'success' ? 'hms-alert-success' : 'hms-alert-error'">
          {{ msg }}
        </div>

        <div class="d-flex gap-3 mt-4">
          <button class="btn-primary-hms" @click="saveAvailability" :disabled="saving">
            <span v-if="saving" class="spinner-border spinner-border-sm me-1"></span>
            <i v-else class="bi bi-check2"></i>
            Save Schedule
          </button>
          <button class="btn-outline-hms" @click="loadAvailability">
            <i class="bi bi-arrow-clockwise"></i> Reset
          </button>
        </div>
      </div>
    </div>

    <!-- Legend -->
    <div class="hms-card p-4 mt-4 fade-in-up stagger-2" style="max-width:700px">
      <h6 style="font-size:0.88rem; font-weight:600; margin-bottom:12px">Time Slots</h6>
      <div class="d-flex gap-4">
        <div class="d-flex align-items-center gap-2">
          <div class="legend-dot" style="background:#ebf8ff; border:1px solid #2b6cb0"></div>
          <span style="font-size:0.82rem">Morning: 8:00 AM – 12:00 PM</span>
        </div>
        <div class="d-flex align-items-center gap-2">
          <div class="legend-dot" style="background:#fffbeb; border:1px solid #b7791f"></div>
          <span style="font-size:0.82rem">Afternoon: 4:00 PM – 9:00 PM</span>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import DashboardLayout from '../../components/DashboardLayout.vue'
import { useAuthStore } from '../../store/auth'
import axios from 'axios'

const auth = useAuthStore()
const loading = ref(true)
const saving = ref(false)
const msg = ref('')
const msgType = ref('success')
const hasExisting = ref(false)

const defaultSchedule = () => ({
  mon: { morning: false, afternoon: false },
  tue: { morning: false, afternoon: false },
  wed: { morning: false, afternoon: false },
  thu: { morning: false, afternoon: false },
  fri: { morning: false, afternoon: false },
  sat: { morning: false, afternoon: false },
  sun: { morning: false, afternoon: false },
})

const schedule = ref(defaultSchedule())

const dayLabel = (k) => ({ mon: 'Monday', tue: 'Tuesday', wed: 'Wednesday', thu: 'Thursday', fri: 'Friday', sat: 'Saturday', sun: 'Sunday' }[k])

const loadAvailability = async () => {
  loading.value = true
  try {
    const r = await axios.get(`/api/availability/${auth.user.id}`)
    if (r.data.data?.schedule) {
      schedule.value = r.data.data.schedule
      hasExisting.value = true
    }
  } catch (e) {
    schedule.value = defaultSchedule()
    hasExisting.value = false
  } finally { loading.value = false }
}

const saveAvailability = async () => {
  saving.value = true; msg.value = ''
  try {
    const data = { doctor_id: auth.user.id, schedule: schedule.value }
    if (hasExisting.value) {
      await axios.patch(`/api/availability/${auth.user.id}`, data)
    } else {
      await axios.post('/api/availability', data)
      hasExisting.value = true
    }
    msgType.value = 'success'
    msg.value = 'Schedule saved successfully!'
  } catch (e) {
    msgType.value = 'error'
    msg.value = e.response?.data?.error || 'Error saving schedule'
  } finally { saving.value = false }
}

onMounted(loadAvailability)
</script>

<style scoped>
.day-row {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 14px 0;
  border-bottom: 1px solid var(--border);
}
.day-row:last-child { border-bottom: none; }
.day-label {
  width: 100px;
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--text-dark);
}
.slots { display: flex; gap: 10px; }
.slot-btn {
  padding: 8px 20px;
  border-radius: 8px;
  border: 1.5px solid var(--border);
  background: var(--bg-main);
  font-size: 0.82rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 6px;
  color: var(--text-muted);
}
.slot-btn.morning.active {
  background: #ebf8ff;
  border-color: #2b6cb0;
  color: #2b6cb0;
}
.slot-btn.afternoon.active {
  background: #fffbeb;
  border-color: #b7791f;
  color: #b7791f;
}
.slot-btn:hover { transform: translateY(-1px); }
.legend-dot { width: 16px; height: 16px; border-radius: 4px; }
</style>