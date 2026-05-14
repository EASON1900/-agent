<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch, provide } from 'vue'
import ChatLayout from './components/chat/ChatLayout.vue'
import { useTheme } from './composables/useTheme'

const { applyTheme } = useTheme()

// Toast notification system
interface Toast {
  id: number
  message: string
  type: 'success' | 'error' | 'info'
}

const toasts = ref<Toast[]>([])
let toastId = 0

function showToast(message: string, type: Toast['type'] = 'info') {
  const id = ++toastId
  toasts.value.push({ id, message, type })
  setTimeout(() => {
    toasts.value = toasts.value.filter((t) => t.id !== id)
  }, 3000)
}

// Watch for dark mode to swap highlight.js theme
let darkStyleEl: HTMLLinkElement | null = null

function loadDarkHighlightTheme() {
  if (darkStyleEl) return
  darkStyleEl = document.createElement('link')
  darkStyleEl.rel = 'stylesheet'
  darkStyleEl.href = 'https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github-dark.min.css'
  document.head.appendChild(darkStyleEl)
}

function removeDarkHighlightTheme() {
  if (darkStyleEl) {
    darkStyleEl.remove()
    darkStyleEl = null
  }
}

if (typeof window !== 'undefined') {
  const observer = new MutationObserver(() => {
    const isDark = document.documentElement.classList.contains('dark')
    if (isDark) {
      loadDarkHighlightTheme()
    } else {
      removeDarkHighlightTheme()
    }
  })
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] })

  // Initial check
  if (document.documentElement.classList.contains('dark')) {
    loadDarkHighlightTheme()
  }

  onUnmounted(() => observer.disconnect())
}

// Provide toast so child components can call it
provide('showToast', showToast)
</script>

<template>
  <ChatLayout />
  <!-- Toast container -->
  <Teleport to="body">
    <div class="fixed bottom-20 left-1/2 -translate-x-1/2 z-[100] flex flex-col items-center gap-2 pointer-events-none">
      <TransitionGroup name="toast">
        <div
          v-for="toast in toasts"
          :key="toast.id"
          :class="{
            'px-4 py-2 rounded-xl text-sm font-medium shadow-lg pointer-events-auto whitespace-nowrap': true,
            'bg-emerald-500 text-white': toast.type === 'success',
            'bg-red-500 text-white': toast.type === 'error',
            'bg-slate-800 dark:bg-slate-200 text-white dark:text-slate-800': toast.type === 'info',
          }"
        >
          {{ toast.message }}
        </div>
      </TransitionGroup>
    </div>
  </Teleport>
</template>

<style>
.toast-enter-active,
.toast-leave-active {
  transition: all 0.3s ease;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateY(12px);
}
</style>
