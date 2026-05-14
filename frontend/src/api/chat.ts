import type { ChatRequest } from '@/types/chat'

const SESSION_KEY = 'chat_session_id'

export function getOrCreateSessionId(): string {
  let id = localStorage.getItem(SESSION_KEY)
  if (!id) {
    id = crypto.randomUUID
      ? crypto.randomUUID()
      : Date.now().toString(36) + Math.random().toString(36).slice(2)
    localStorage.setItem(SESSION_KEY, id)
  }
  return id
}

export function createNewSessionId(): string {
  const id = crypto.randomUUID
    ? crypto.randomUUID()
    : Date.now().toString(36) + Math.random().toString(36).slice(2)
  localStorage.setItem(SESSION_KEY, id)
  return id
}

export async function checkHealth(): Promise<boolean> {
  try {
    const res = await fetch('/api/health')
    return res.ok
  } catch {
    return false
  }
}

export async function clearConversation(sessionId: string): Promise<void> {
  await fetch(`/api/chat/${sessionId}`, { method: 'DELETE' })
}

export function createChatBody(message: string, sessionId: string): ChatRequest {
  return { message, session_id: sessionId }
}

export function createChatFetch(
  body: ChatRequest,
  signal?: AbortSignal
): Promise<Response> {
  return fetch('/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
    signal,
  })
}
