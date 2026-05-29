<template>
  <div class="hms-layout">
    <Sidebar />
    <div class="hms-main">
      <Topbar :title="title" :subtitle="subtitle" :name="name" />
      <div class="hms-content">
        <slot />
      </div>
    </div>
  </div>
</template>

<script setup>
import Sidebar from './Sidebar.vue'
import Topbar from './Topbar.vue'
defineProps({ title: String, subtitle: String, name: String })
</script>

<style scoped>
.hms-content {
  padding: 28px;
}
</style>