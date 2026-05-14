<script setup lang="ts">
import { useChatStore } from '@/stores/chat'
import { useTheme } from '@/composables/useTheme'
import { Sun, Moon, Monitor, MessageSquarePlus, PanelLeftClose, PanelLeft, Trash2 } from 'lucide-vue-next'

interface Props {
  collapsed: boolean
  mobileOpen: boolean
}

defineProps<Props>()

const emit = defineEmits<{
  toggle: []
  closeMobile: []
}>()

const store = useChatStore()
const { theme, toggleTheme } = useTheme()

function handleNewChat() {
  store.clearChat()
  emit('closeMobile')
}
</script>

<template>
  <aside
    :class="{
      'fixed inset-y-0 left-0 z-50 flex flex-col bg-white dark:bg-slate-900 border-r border-slate-200 dark:border-slate-800 transition-all duration-300': true,
      'w-[260px]': !collapsed,
      'w-0 overflow-hidden': collapsed,
      'translate-x-0': mobileOpen,
      '-translate-x-full': !mobileOpen && collapsed,
      'lg:relative lg:translate-x-0': true,
    }"
  >
    <div class="flex flex-col h-full p-4" :class="{ 'hidden': collapsed && !mobileOpen }">
      <!-- Logo area -->
      <div class="flex items-center gap-3 mb-6">
        <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-white font-bold text-sm flex-shrink-0">
          畅
        </div>
        <span class="font-semibold text-slate-800 dark:text-slate-100 text-sm">畅扫智能客服</span>
        <button
          class="lg:hidden ml-auto p-1 text-slate-400 hover:text-slate-600 dark:hover:text-slate-300"
          @click="emit('closeMobile')"
        >
          <PanelLeftClose :size="18" />
        </button>
      </div>

      <!-- New chat button -->
      <button
        class="flex items-center gap-2.5 w-full px-4 py-2.5 text-sm font-medium text-slate-700 dark:text-slate-200 bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 rounded-xl transition-all duration-200 mb-4"
        @click="handleNewChat"
      >
        <MessageSquarePlus :size="18" />
        新建对话
      </button>

      <!-- Session list (placeholder for now) -->
      <div class="flex-1 overflow-y-auto min-h-0">
        <p class="text-xs text-slate-400 dark:text-slate-500 px-1 mb-2">会话列表</p>
        <div class="text-xs text-slate-400 dark:text-slate-500 px-2 py-4 text-center">
          暂无历史会话
        </div>
      </div>

      <!-- Bottom actions -->
      <div class="border-t border-slate-200 dark:border-slate-800 pt-3 space-y-1">
        <!-- Theme toggle -->
        <button
          class="flex items-center gap-2.5 w-full px-3 py-2 text-sm text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 rounded-lg transition-colors"
          @click="toggleTheme"
        >
          <Sun v-if="theme === 'light'" :size="18" />
          <Moon v-else-if="theme === 'dark'" :size="18" />
          <Monitor v-else :size="18" />
          <span>
            {{ theme === 'light' ? '亮色模式' : theme === 'dark' ? '暗色模式' : '跟随系统' }}
          </span>
        </button>

        <!-- Clear conversation -->
        <button
          class="flex items-center gap-2.5 w-full px-3 py-2 text-sm text-slate-600 dark:text-slate-400 hover:bg-red-50 dark:hover:bg-red-900/20 hover:text-red-600 dark:hover:text-red-400 rounded-lg transition-colors"
          @click="handleNewChat"
        >
          <Trash2 :size="18" />
          <span>清除对话</span>
        </button>
      </div>
    </div>
  </aside>
</template>
