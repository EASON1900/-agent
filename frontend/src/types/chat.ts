export interface Message {
  role: 'user' | 'assistant'
  content: string
  timestamp?: number
}

export interface ChatRequest {
  message: string
  session_id: string
}

export interface ChatState {
  sessionId: string
  messages: Message[]
  loading: boolean
  error: string | null
}
