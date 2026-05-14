<script setup lang="ts">
import { ref, onMounted, onUnmounted, computed, watch } from 'vue'
import { useChatStore } from '@/stores/chat'
import { useSSE } from '@/composables/useSSE'
import { useScrollToBottom } from '@/composables/useScrollToBottom'
import ChatHeader from './ChatHeader.vue'
import MessageList from './MessageList.vue'
import ChatInput from './ChatInput.vue'

const emit = defineEmits<{
  openSidebar: []
  toggleSidebar: []
}>()

const store = useChatStore()
const messagesContainer = ref<HTMLElement | null>(null)

// A reactive counter to trigger scroll
const scrollTrigger = ref(0)
const { onScroll, scrollToBottom } = useScrollToBottom(messagesContainer, scrollTrigger)

// SSE composable
const { start: startSSE, stop: stopSSE } = useSSE()

async function handleSend(text: string) {
  if (store.loading) return

  store.addMessage({ role: 'user', content: text })
  scrollTrigger.value++
  store.setLoading(true)
  store.setError(null)

  store.addMessage({ role: 'assistant', content: '' })

  await startSSE(text, store.sessionId, {
    onToken(token: string) {
      store.updateLastAssistant(
        (store.messages[store.messages.length - 1]?.content || '') + token
      )
      scrollTrigger.value++
    },
    onDone() {
      store.setLoading(false)
      scrollTrigger.value++
      updatePageTitle(false)
    },
    onError(err: Error) {
      store.setError(err.message)
      // Replace the empty assistant message with error
      store.updateLastAssistant('抱歉，服务暂时不可用，请稍后再试。')
      store.setLoading(false)
      scrollTrigger.value++
      updatePageTitle(false)
    },
  })
}

function handleStop() {
  stopSSE()
  store.setLoading(false)
  updatePageTitle(false)
}

async function handleClear() {
  stopSSE()
  await store.clearChat()
  await scrollToBottom(false)
}

// Page title update on streaming
function updatePageTitle(streaming: boolean) {
  if (streaming) {
    document.title = '(1) 新消息 · 畅扫机器人智能客服'
  } else {
    document.title = '畅扫机器人智能客服'
  }
}

// Keyboard shortcut: Ctrl+K / Cmd+K to focus input
function handleGlobalKeydown(e: KeyboardEvent) {
  if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
    e.preventDefault()
    // Will be emitted through ChatInput ref pattern
  }
}

onMounted(() => {
  document.addEventListener('keydown', handleGlobalKeydown)
})

onUnmounted(() => {
  document.removeEventListener('keydown', handleGlobalKeydown)
})
</script>

<template>
  <div class="flex-1 flex flex-col min-w-0 bg-white dark:bg-slate-900">
    <ChatHeader
      :online="true"
      @open-sidebar="emit('openSidebar')"
      @toggle-sidebar="emit('toggleSidebar')"
      @clear="handleClear"
    />

    <MessageList
      ref="messagesContainer"
      :messages="store.messages"
      :loading="store.loading"
      :error="store.error"
      @scroll="onScroll"
      @send-hint="handleSend"
    />

    <ChatInput
      :loading="store.loading"
      @send="handleSend"
      @stop="handleStop"
    />
  </div>
</template>
