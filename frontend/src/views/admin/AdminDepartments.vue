<template>
  <DashboardLayout title="Departments" subtitle="Manage hospital departments">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div style="font-size:0.85rem; color:var(--text-muted)">{{ departments.length }} departments</div>
      <button class="btn-primary-hms" @click="openModal()"><i class="bi bi-plus-lg"></i> Add Department</button>
    </div>

    <div v-if="loading" class="text-center p-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="row g-4">
      <div v-for="dept in departments" :key="dept.id" class="col-md-6 col-xl-4 fade-in-up">
        <div class="hms-card dept-card">
          <div class="dept-icon"><i class="bi bi-building-heart"></i></div>
          <h6 class="dept-name">{{ dept.dep_name }}</h6>
          <p class="dept-desc">{{ dept.description || 'No description available.' }}</p>
          <div class="dept-actions">
            <button class="btn-outline-hms" @click="openModal(dept)"><i class="bi bi-pencil"></i> Edit</button>
            <button class="btn-danger-hms" @click="deleteDept(dept.id)"><i class="bi bi-trash"></i></button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal -->
    <div v-if="showModal" class="hms-modal-overlay" @click.self="showModal = false">
      <div class="hms-modal">
        <div class="d-flex justify-content-between align-items-center mb-4">
          <h5 style="font-family:var(--font-display); margin:0">{{ editing ? 'Edit Department' : 'Add Department' }}</h5>
          <button class="modal-close" @click="showModal = false"><i class="bi bi-x-lg"></i></button>
        </div>
        <div v-if="err" class="hms-alert hms-alert-error">{{ err }}</div>
        <form @submit.prevent="save">
          <div class="mb-3">
            <label class="hms-label">Department Name *</label>
            <input v-model="form.dep_name" type="text" class="hms-input" required />
          </div>
          <div class="mb-4">
            <label class="hms-label">Description</label>
            <textarea v-model="form.description" class="hms-input" rows="3" style="height:auto"></textarea>
          </div>
          <div class="d-flex gap-2 justify-content-end">
            <button type="button" class="btn-outline-hms" @click="showModal = false">Cancel</button>
            <button type="submit" class="btn-primary-hms" :disabled="saving">
              <span v-if="saving" class="spinner-border spinner-border-sm me-1"></span>
              {{ editing ? 'Save' : 'Create' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </DashboardLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import DashboardLayout from '../../components/DashboardLayout.vue'
import axios from 'axios'

const departments = ref([])
const loading = ref(true)
const showModal = ref(false)
const editing = ref(false)
const editId = ref(null)
const saving = ref(false)
const err = ref('')
const form = ref({ dep_name: '', description: '' })

const fetch = async () => {
  try { const r = await axios.get('/api/department'); departments.value = r.data.data || [] }
  catch (e) {} finally { loading.value = false }
}

const openModal = (d = null) => {
  err.value = ''
  if (d) { editing.value = true; editId.value = d.id; form.value = { dep_name: d.dep_name, description: d.description } }
  else { editing.value = false; editId.value = null; form.value = { dep_name: '', description: '' } }
  showModal.value = true
}

const save = async () => {
  saving.value = true; err.value = ''
  try {
    if (editing.value) await axios.patch(`/api/department/${editId.value}`, form.value)
    else await axios.post('/api/department', form.value)
    showModal.value = false; fetch()
  } catch (e) { err.value = e.response?.data?.error || 'Error' }
  finally { saving.value = false }
}

const deleteDept = async (id) => {
  if (!confirm('Delete this department and all its doctors?')) return
  try { await axios.delete(`/api/department/${id}`); fetch() } catch (e) { alert('Error deleting') }
}

onMounted(fetch)
</script>

<style scoped>
.dept-card { padding: 24px; text-align: center; }
.dept-icon { width: 56px; height: 56px; background: linear-gradient(135deg, #ebf8ff, #e6fffa); border-radius: 14px; display: flex; align-items: center; justify-content: center; font-size: 24px; color: var(--primary); margin: 0 auto 14px; }
.dept-name { font-family: var(--font-display); font-weight: 600; font-size: 1rem; margin-bottom: 8px; }
.dept-desc { font-size: 0.82rem; color: var(--text-muted); line-height: 1.5; margin-bottom: 16px; }
.dept-actions { display: flex; gap: 8px; justify-content: center; }
.modal-close { background: none; border: none; font-size: 16px; color: var(--text-muted); cursor: pointer; }
</style>