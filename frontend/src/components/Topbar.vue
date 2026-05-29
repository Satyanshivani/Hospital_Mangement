<template>
  <header class="hms-topbar">
    <div class="page-title">
      <h5>{{ title }}</h5>
      <span class="breadcrumb-text">{{ subtitle }}</span>
    </div>
    <div class="ms-auto d-flex align-items-center gap-3">
      <div class="user-chip">
        <div class="avatar">{{ initials }}</div>
        <div>
          <div class="user-name">{{ userName }}</div>
          <div class="user-role">{{ roleLabel }}</div>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { computed } from 'vue'
import { useAuthStore } from '../store/auth'

const props = defineProps({ title: String, subtitle: String, name: String })
const auth = useAuthStore()

const roleLabel = computed(() => {
  if (auth.isAdmin) return 'Administrator'
  if (auth.isDoctor) return 'Doctor'
  return 'Patient'
})

const userName = computed(() => props.name || 'User')
const initials = computed(() => {
  const n = userName.value
  return n.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2)
})
</script>

<style scoped>
.page-title h5 {
  font-family: var(--font-display);
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--text-dark);
  margin: 0;
}
.breadcrumb-text {
  font-size: 0.78rem;
  color: var(--text-muted);
}
.user-chip {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 6px 14px 6px 6px;
  background: var(--bg-main);
  border-radius: 40px;
  border: 1px solid var(--border);
}
.avatar {
  width: 34px; height: 34px;
  background: linear-gradient(135deg, var(--primary), var(--teal));
  border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  color: white;
  font-size: 0.78rem;
  font-weight: 700;
}
.user-name { font-size: 0.82rem; font-weight: 600; color: var(--text-dark); }
.user-role { font-size: 0.72rem; color: var(--text-muted); }
</style>