<script setup lang="ts">
import { ref } from 'vue'
import ChatSidebar from './ChatSidebar.vue'
import ChatMain from './ChatMain.vue'

const sidebarOpen = ref(false)
const sidebarCollapsed = ref(true)

function toggleSidebar() {
  sidebarCollapsed.value = !sidebarCollapsed.value
}
</script>

<template>
  <div class="flex h-screen bg-slate-50 dark:bg-slate-950 overflow-hidden">
    <!-- Sidebar overlay on mobile -->
    <Teleport to="body">
      <div
        v-if="sidebarOpen"
        class="fixed inset-0 bg-black/40 z-40 lg:hidden"
        @click="sidebarOpen = false"
      />
    </Teleport>

    <ChatSidebar
      :collapsed="sidebarCollapsed"
      :mobile-open="sidebarOpen"
      @toggle="toggleSidebar"
      @close-mobile="sidebarOpen = false"
    />

    <ChatMain
      @open-sidebar="sidebarOpen = true"
      @toggle-sidebar="toggleSidebar"
    />
  </div>
</template>
