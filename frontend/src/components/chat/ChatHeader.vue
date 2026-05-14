<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { checkHealth } from '@/api/chat'
import { PanelLeft, Trash2, Wifi, WifiOff } from 'lucide-vue-next'
import IconButton from '@/components/ui/IconButton.vue'

interface Props {
  online: boolean
}

defineProps<Props>()

defineEmits<{
  openSidebar: []
  toggleSidebar: []
  clear: []
}>()

const healthStatus = ref<boolean | null>(null)
let healthTimer: ReturnType<typeof setInterval> | null = null

async function pollHealth() {
  healthStatus.value = await checkHealth()
}

onMounted(() => {
  pollHealth()
  healthTimer = setInterval(pollHealth, 30000)
})

onUnmounted(() => {
  if (healthTimer) clearInterval(healthTimer)
})
</script>

<template>
  <header class="flex items-center gap-3 px-4 py-3 border-b border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 flex-shrink-0">
    <!-- Sidebar toggle (desktop) -->
    <button
      class="hidden lg:flex items-center justify-center w-8 h-8 rounded-lg text-slate-400 hover:text-slate-600 dark:hover:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
      @click="$emit('toggleSidebar')"
      title="切换侧边栏"
    >
      <PanelLeft :size="18" />
    </button>

    <!-- Sidebar toggle (mobile) -->
    <button
      class="lg:hidden flex items-center justify-center w-8 h-8 rounded-lg text-slate-400 hover:text-slate-600 dark:hover:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
      @click="$emit('openSidebar')"
      title="菜单"
    >
      <PanelLeft :size="18" />
    </button>

    <!-- Title -->
    <div class="flex-1 flex items-center gap-2 min-w-0">
      <div class="w-7 h-7 rounded-lg bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-white font-bold text-xs flex-shrink-0 lg:hidden">
        畅
      </div>
      <h1 class="text-sm font-semibold text-slate-800 dark:text-slate-100 truncate">
        畅扫机器人智能客服
      </h1>
    </div>

    <!-- Health indicator -->
    <div
      class="flex items-center gap-1.5 text-xs"
      :class="healthStatus === true ? 'text-emerald-500' : healthStatus === false ? 'text-red-500' : 'text-slate-400'"
    >
      <Wifi v-if="healthStatus === true" :size="14" />
      <WifiOff v-else-if="healthStatus === false" :size="14" />
      <span class="hidden sm:inline">
        {{ healthStatus === true ? '已连接' : healthStatus === false ? '已断开' : '检测中' }}
      </span>
    </div>

    <!-- Clear button -->
    <IconButton title="清除对话" size="sm" @click="$emit('clear')">
      <Trash2 :size="16" />
    </IconButton>
  </header>
</template>
