import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { Message } from '@/types/chat'
import { getOrCreateSessionId, createNewSessionId, clearConversation } from '@/api/chat'

export const useChatStore = defineStore('chat', () => {
  const sessionId = ref(getOrCreateSessionId())
  const messages = ref<Message[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)
  const abortController = ref<AbortController | null>(null)

  const lastMessage = computed(() =>
    messages.value.length > 0 ? messages.value[messages.value.length - 1] : null
  )
  const messageCount = computed(() => messages.value.length)
  const isStreaming = computed(() => loading.value)

  function addMessage(msg: Message) {
    messages.value.push({ ...msg, timestamp: Date.now() })
  }

  function updateLastAssistant(content: string) {
    const last = messages.value[messages.value.length - 1]
    if (last && last.role === 'assistant') {
      last.content = content
    }
  }

  async function clearChat() {
    abortController.value?.abort()
    try {
      await clearConversation(sessionId.value)
    } catch {
      // ignore cleanup errors
    }
    messages.value = []
    loading.value = false
    error.value = null
    sessionId.value = createNewSessionId()
  }

  function setLoading(val: boolean) {
    loading.value = val
  }

  function setError(val: string | null) {
    error.value = val
  }

  function setAbortController(ctrl: AbortController | null) {
    abortController.value = ctrl
  }

  function stopGeneration() {
    abortController.value?.abort()
    setLoading(false)
    setAbortController(null)
  }

  return {
    sessionId,
    messages,
    loading,
    error,
    lastMessage,
    messageCount,
    isStreaming,
    addMessage,
    updateLastAssistant,
    clearChat,
    setLoading,
    setError,
    setAbortController,
    stopGeneration,
  }
})
