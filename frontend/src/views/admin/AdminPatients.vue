<template>
  <DashboardLayout title="Patients" subtitle="Manage patient records">
    <div class="hms-card p-3 mb-4 fade-in-up">
      <div class="input-with-icon">
        <i class="bi bi-search"></i>
        <input v-model="search" type="text" class="hms-input" placeholder="Search by name, email or contact..." />
      </div>
    </div>

    <div v-if="loading" class="text-center p-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="hms-card fade-in-up stagger-1">
      <div class="card-header-hms mb-0 p-4 pb-0">
        <h6>All Patients ({{ filteredPatients.length }})</h6>
      </div>
      <div class="table-responsive">
        <table class="hms-table">
          <thead>
            <tr>
              <th>Patient</th>
              <th>Contact</th>
              <th>Gender</th>
              <th>DOB</th>
              <th>Address</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="p in filteredPatients" :key="p.user_id">
              <td>
                <div class="d-flex align-items-center gap-2">
                  <div class="mini-avatar">{{ initials(p.name) }}</div>
                  <div>
                    <div class="fw-medium" style="font-size:0.88rem">{{ p.name }}</div>
                    <div style="font-size:0.76rem; color:var(--text-muted)">{{ p.email }}</div>
                  </div>
                </div>
              </td>
              <td style="font-size:0.85rem">{{ p.contact_number }}</td>
              <td><span class="text-capitalize" style="font-size:0.85rem">{{ p.gender }}</span></td>
              <td style="font-size:0.85rem">{{ p.date_of_birth }}</td>
              <td style="font-size:0.85rem; max-width:150px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap">{{ p.address || 'N/A' }}</td>
              <td><span class="status-badge" :class="p.active ? 'badge-completed' : 'badge-cancelled'">{{ p.active ? 'Active' : 'Blacklisted' }}</span></td>
              <td>
                <div class="d-flex gap-2">
                  <button class="btn-outline-hms" style="padding:5px 10px; font-size:0.78rem" @click="toggleStatus(p)">
                    {{ p.active ? 'Blacklist' : 'Activate' }}
                  </button>
                  <button class="btn-danger-hms" style="padding:5px 10px" @click="deletePatient(p.user_id)">
                    <i class="bi bi-trash"></i>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="filteredPatients.length === 0" class="empty-state p-5">
          <i class="bi bi-people"></i>
          <p>No patients found</p>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import DashboardLayout from '../../components/DashboardLayout.vue'
import axios from 'axios'

const patients = ref([])
const loading = ref(true)
const search = ref('')

const filteredPatients = computed(() => {
  const q = search.value.toLowerCase()
  return q ? patients.value.filter(p => p.name?.toLowerCase().includes(q) || p.email?.toLowerCase().includes(q) || p.contact_number?.includes(q)) : patients.value
})

const initials = (name) => name?.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2) || '?'

const fetchPatients = async () => {
  try { 
    const r = await axios.get('/api/patient');
    
    // 1. Log the exact response to your browser console
    console.log("Full API Response:", r); 
    
    // 2. Safely handle either a nested { data: [...] } object or a direct array
    patients.value = r.data.data || r.data || []; 
    
  } catch (e) {
    // 3. Stop hiding errors! Print them so you can see what went wrong
    console.error("Error fetching patients:", e);
    alert("Failed to load patients. Please check the browser console.");
  } finally { 
    loading.value = false;
  }
}

const toggleStatus = async (p) => {
  try { await axios.patch(`/api/patient/${p.user_id}`, { active: !p.active }); fetchPatients() } catch (e) {}
}

const deletePatient = async (id) => {
  if (!confirm('Delete this patient?')) return
  try { await axios.delete(`/api/patient/${id}`); fetchPatients() } catch (e) {}
}

onMounted(fetchPatients)
</script>

<style scoped>
.card-header-hms { display: flex; align-items: center; justify-content: space-between; }
.card-header-hms h6 { font-family: var(--font-display); font-weight: 600; font-size: 1rem; margin: 0; }
.mini-avatar {
  width: 34px; height: 34px; border-radius: 8px;
  background: linear-gradient(135deg, var(--primary), var(--teal));
  color: white; display: flex; align-items: center; justify-content: center;
  font-weight: 700; font-size: 0.75rem; flex-shrink: 0;
}
.input-with-icon { position: relative; }
.input-with-icon > i { position: absolute; left: 14px; top: 50%; transform: translateY(-50%); color: var(--text-muted); pointer-events: none; }
.input-with-icon .hms-input { padding-left: 40px; }
.empty-state { text-align: center; color: var(--text-muted); }
.empty-state i { font-size: 3rem; display: block; margin-bottom: 8px; opacity: 0.3; }
</style>