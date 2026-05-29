<template>
  <DashboardLayout title="Doctors" subtitle="Manage doctor profiles">
    <div class="d-flex justify-content-between align-items-center mb-4 fade-in-up">
      <div>
        <div style="font-size:0.85rem; color:var(--text-muted)">{{ doctors.length }} doctors registered</div>
      </div>
      <button class="btn-primary-hms" @click="openModal()">
        <i class="bi bi-plus-lg"></i> Add Doctor
      </button>
    </div>

    <!-- Search -->
    <div class="hms-card p-3 mb-4 fade-in-up stagger-1">
      <div class="input-with-icon">
        <i class="bi bi-search"></i>
        <input v-model="search" type="text" class="hms-input" placeholder="Search by name or specialization..." />
      </div>
    </div>

    <!-- Doctors Grid -->
    <div v-if="loading" class="text-center p-5">
      <div class="spinner-border text-primary"></div>
    </div>
    <div v-else class="row g-4">
      <div v-for="doc in filteredDoctors" :key="doc.user_id" class="col-md-6 col-xl-4 fade-in-up">
        <div class="hms-card doctor-card">
          <div class="doctor-card-header">
            <div class="doctor-avatar">{{ initials(doc.name) }}</div>
            <div class="ms-3">
              <div class="doctor-name">{{ doc.name }}</div>
              <div class="doctor-spec">{{ doc.specialization }}</div>
            </div>
            <div class="ms-auto">
              <span class="status-badge" :class="doc.active ? 'badge-completed' : 'badge-cancelled'">
                {{ doc.active ? 'Active' : 'Inactive' }}
              </span>
            </div>
          </div>
          <div class="doctor-info">
            <div class="info-row"><i class="bi bi-mortarboard"></i> {{ doc.qualification || 'N/A' }}</div>
            <div class="info-row"><i class="bi bi-clock-history"></i> {{ doc.experience || 0 }} years experience</div>
            <div class="info-row"><i class="bi bi-envelope"></i> {{ doc.email }}</div>
          </div>
          <div v-if="doc.short_bio" class="doctor-bio">{{ doc.short_bio }}</div>
          <div class="doctor-actions">
            <button class="btn-outline-hms" @click="openModal(doc)">
              <i class="bi bi-pencil"></i> Edit
            </button>
            <button class="btn-danger-hms" @click="deleteDoctor(doc.user_id)">
              <i class="bi bi-trash"></i>
            </button>
            <button class="btn-outline-hms" @click="toggleActive(doc)" style="font-size:0.78rem">
              {{ doc.active ? 'Blacklist' : 'Activate' }}
            </button>
          </div>
        </div>
      </div>
      <div v-if="filteredDoctors.length === 0" class="col-12">
        <div class="empty-state hms-card p-5">
          <i class="bi bi-person-badge"></i>
          <p>No doctors found</p>
        </div>
      </div>
    </div>

    <!-- Modal -->
    <div v-if="showModal" class="hms-modal-overlay" @click.self="showModal = false">
      <div class="hms-modal">
        <div class="modal-header-hms">
          <h5>{{ editing ? 'Edit Doctor' : 'Add New Doctor' }}</h5>
          <button class="modal-close" @click="showModal = false"><i class="bi bi-x-lg"></i></button>
        </div>
        <div v-if="modalError" class="hms-alert hms-alert-error">{{ modalError }}</div>
        <form @submit.prevent="saveDoctor">
          <div class="row g-3">
            <div class="col-md-6">
              <label class="hms-label">Full Name *</label>
              <input v-model="form.name" type="text" class="hms-input" required />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Email *</label>
              <input v-model="form.email" type="email" class="hms-input" :required="!editing" />
            </div>
            <div class="col-md-6" v-if="!editing">
              <label class="hms-label">Password *</label>
              <input v-model="form.password" type="password" class="hms-input" required />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Specialization *</label>
              <input v-model="form.specialization" type="text" class="hms-input" required />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Qualification</label>
              <input v-model="form.qualification" type="text" class="hms-input" placeholder="MBBS, MD..." />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Experience (years)</label>
              <input v-model.number="form.experience" type="number" class="hms-input" min="0" />
            </div>
            <div class="col-md-6">
              <label class="hms-label">Department</label>
              <select v-model.number="form.department_id" class="hms-input">
                <option value="">Select Department</option>
                <option v-for="d in departments" :key="d.id" :value="d.id">{{ d.dep_name }}</option>
              </select>
            </div>
            <div class="col-12">
              <label class="hms-label">Short Bio</label>
              <textarea v-model="form.short_bio" class="hms-input" rows="3" style="height:auto"></textarea>
            </div>
          </div>
          <div class="d-flex gap-2 mt-4 justify-content-end">
            <button type="button" class="btn-outline-hms" @click="showModal = false">Cancel</button>
            <button type="submit" class="btn-primary-hms" :disabled="saving">
              <span v-if="saving" class="spinner-border spinner-border-sm me-1"></span>
              {{ editing ? 'Save Changes' : 'Create Doctor' }}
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

const doctors = ref([])
const departments = ref([])
const loading = ref(true)
const search = ref('')
const showModal = ref(false)
const editing = ref(false)
const editId = ref(null)
const saving = ref(false)
const modalError = ref('')

const form = ref({ name: '', email: '', password: '', specialization: '', qualification: '', experience: 0, department_id: '', short_bio: '' })

const filteredDoctors = computed(() => {
  const q = search.value.toLowerCase()
  return q ? doctors.value.filter(d => d.name?.toLowerCase().includes(q) || d.specialization?.toLowerCase().includes(q)) : doctors.value
})

const initials = (name) => name?.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2) || '?'

const fetchDoctors = async () => {
  try {
    const res = await axios.get('/api/doctor')
    doctors.value = res.data.data || []
  } catch (e) {} finally { loading.value = false }
}
const fetchDepts = async () => {
  try { const res = await axios.get('/api/department'); departments.value = res.data.data || [] } catch (e) {}
}

const openModal = (doc = null) => {
  modalError.value = ''
  if (doc) {
    editing.value = true
    editId.value = doc.user_id
    form.value = { name: doc.name, email: doc.email, specialization: doc.specialization, qualification: doc.qualification, experience: doc.experience, department_id: doc.department_id, short_bio: doc.short_bio }
  } else {
    editing.value = false
    editId.value = null
    form.value = { name: '', email: '', password: '', specialization: '', qualification: '', experience: 0, department_id: '', short_bio: '' }
  }
  showModal.value = true
}

const saveDoctor = async () => {
  saving.value = true; modalError.value = ''
  try {
    if (editing.value) {
      await axios.patch(`/api/doctor/${editId.value}`, form.value)
    } else {
      await axios.post('/api/doctor', form.value)
    }
    showModal.value = false
    fetchDoctors()
  } catch (e) { modalError.value = e.response?.data?.error || 'Error saving doctor.' }
  finally { saving.value = false }
}

const deleteDoctor = async (id) => {
  if (!confirm('Delete this doctor? This cannot be undone.')) return
  try { await axios.delete(`/api/doctor/${id}`); fetchDoctors() } catch (e) { alert('Error deleting doctor') }
}

const toggleActive = async (doc) => {
  try { await axios.patch(`/api/doctor/${doc.user_id}`, { active: !doc.active }); fetchDoctors() } catch (e) {}
}

onMounted(() => { fetchDoctors(); fetchDepts() })
</script>

<style scoped>
.doctor-card { padding: 20px; transition: transform 0.2s; }
.doctor-card:hover { transform: translateY(-2px); }
.doctor-card-header { display: flex; align-items: center; margin-bottom: 14px; }
.doctor-avatar {
  width: 48px; height: 48px; border-radius: 12px;
  background: linear-gradient(135deg, var(--primary), var(--teal));
  color: white; display: flex; align-items: center; justify-content: center;
  font-weight: 700; font-size: 1rem; flex-shrink: 0;
}
.doctor-name { font-weight: 600; font-size: 0.95rem; }
.doctor-spec { font-size: 0.78rem; color: var(--teal); font-weight: 500; }
.doctor-info { margin-bottom: 12px; }
.info-row { font-size: 0.82rem; color: var(--text-muted); display: flex; align-items: center; gap: 6px; padding: 3px 0; }
.info-row i { color: var(--primary); font-size: 13px; }
.doctor-bio { font-size: 0.8rem; color: var(--text-muted); font-style: italic; margin-bottom: 14px; padding: 8px; background: var(--bg-main); border-radius: 6px; }
.doctor-actions { display: flex; gap: 8px; flex-wrap: wrap; }
.modal-header-hms { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.modal-header-hms h5 { font-family: var(--font-display); font-size: 1.2rem; margin: 0; }
.modal-close { background: none; border: none; font-size: 16px; color: var(--text-muted); cursor: pointer; }
.input-with-icon { position: relative; }
.input-with-icon > i { position: absolute; left: 14px; top: 50%; transform: translateY(-50%); color: var(--text-muted); pointer-events: none; }
.input-with-icon .hms-input { padding-left: 40px; }
.empty-state { text-align: center; color: var(--text-muted); }
.empty-state i { font-size: 3rem; display: block; margin-bottom: 8px; opacity: 0.3; }
</style>