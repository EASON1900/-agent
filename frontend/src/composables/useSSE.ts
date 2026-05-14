import { ref, type Ref } from 'vue'
import { createChatBody, createChatFetch } from '@/api/chat'

interface UseSSEOptions {
  onToken: (token: string) => void
  onDone: () => void
  onError: (err: Error) => void
}

export function useSSE() {
  const isActive = ref(false)
  const abortController = ref<AbortController | null>(null)

  async function start(
    message: string,
    sessionId: string,
    options: UseSSEOptions
  ) {
    isActive.value = true
    abortController.value = new AbortController()

    try {
      const response = await createChatFetch(
        createChatBody(message, sessionId),
        abortController.value.signal
      )

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`)
      }

      const reader = response.body!.getReader()
      const decoder = new TextDecoder()
      let buffer = ''

      while (true) {
        const { done, value } = await reader.read()
        if (done) break

        buffer += decoder.decode(value, { stream: true })
        const lines = buffer.split('\n')
        // Keep the last potentially incomplete line in the buffer
        buffer = lines.pop() || ''

        for (const line of lines) {
          if (line.startsWith('data: ')) {
            const data = line.slice(6)
            if (data === '[DONE]') continue
            options.onToken(data)
          }
        }
      }
      options.onDone()
    } catch (e: any) {
      if (e.name === 'AbortError') return
      options.onError(e instanceof Error ? e : new Error(String(e)))
    } finally {
      isActive.value = false
      abortController.value = null
    }
  }

  function stop() {
    abortController.value?.abort()
    isActive.value = false
  }

  return { isActive, start, stop }
}
