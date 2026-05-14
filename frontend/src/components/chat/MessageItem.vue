<script setup lang="ts">
import { computed, ref } from 'vue'
import type { Message } from '@/types/chat'
import { Bot, User, Copy, Check } from 'lucide-vue-next'
import CodeBlock from './CodeBlock.vue'

interface Props {
  message: Message
  isLast: boolean
}

const props = defineProps<Props>()

const copied = ref(false)
const showCopy = ref(false)

const formattedTime = computed(() => {
  if (!props.message.timestamp) return ''
  const d = new Date(props.message.timestamp)
  const now = new Date()
  const diff = now.getTime() - d.getTime()

  if (diff < 60000) return '刚刚'
  if (diff < 3600000) return `${Math.floor(diff / 60000)} 分钟前`

  const isToday = d.toDateString() === now.toDateString()
  if (isToday) {
    return d.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  }

  return d.toLocaleDateString('zh-CN', { month: '2-digit', day: '2-digit' }) +
    ' ' + d.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
})

function renderMarkdown(content: string): string {
  // Will be processed by the markdown-it renderer in the template
  return content
}

async function copyContent() {
  try {
    await navigator.clipboard.writeText(props.message.content)
    copied.value = true
    setTimeout(() => { copied.value = false }, 2000)
  } catch {
    // fallback
  }
}

// Split content to extract code blocks for separate rendering
const contentParts = computed(() => {
  const content = props.message.content
  const parts: { type: 'markdown' | 'code'; content: string; lang?: string }[] = []

  const codeBlockRegex = /```(\w*)\n?([\s\S]*?)```/g
  let lastIndex = 0
  let match

  while ((match = codeBlockRegex.exec(content)) !== null) {
    // Text before code block
    if (match.index > lastIndex) {
      const before = content.slice(lastIndex, match.index).trim()
      if (before) {
        parts.push({ type: 'markdown', content: before })
      }
    }
    // Code block
    parts.push({ type: 'code', content: match[2].trim(), lang: match[1] || undefined })
    lastIndex = match.index + match[0].length
  }

  // Remaining text
  if (lastIndex < content.length) {
    const remaining = content.slice(lastIndex).trim()
    if (remaining) {
      parts.push({ type: 'markdown', content: remaining })
    }
  }

  // If no code blocks at all, treat entire content as markdown
  if (parts.length === 0 && content.trim()) {
    parts.push({ type: 'markdown', content: content.trim() })
  }

  return parts
})

// Import markdown-it for rendering
import MarkdownIt from 'markdown-it'
import hljs from 'highlight.js'

const md = new MarkdownIt({
  html: false,
  breaks: true,
  linkify: true,
  highlight(str: string, lang: string) {
    if (lang && hljs.getLanguage(lang)) {
      try {
        return hljs.highlight(str, { language: lang }).value
      } catch {}
    }
    return ''
  },
})

function renderHtml(text: string): string {
  return md.render(text)
}

function sanitizeText(text: string): string {
  const div = document.createElement('div')
  div.textContent = text
  return div.innerHTML.replace(/\n/g, '<br>')
}
</script>

<template>
  <div
    :class="{
      'flex gap-3 animate-slide-up py-2': true,
      'flex-row-reverse': message.role === 'user',
    }"
    @mouseenter="showCopy = true"
    @mouseleave="showCopy = false"
  >
    <!-- Avatar -->
    <div
      :class="{
        'w-8 h-8 rounded-xl flex items-center justify-center flex-shrink-0': true,
        'bg-gradient-to-br from-indigo-500 to-indigo-600 text-white':
          message.role === 'user',
        'bg-gradient-to-br from-emerald-400 to-teal-500 text-white':
          message.role === 'assistant',
      }"
    >
      <User v-if="message.role === 'user'" :size="16" />
      <Bot v-else :size="16" />
    </div>

    <!-- Bubble -->
    <div
      :class="{
        'max-w-[78%] group relative': true,
      }"
    >
      <!-- Copy button (appears on hover for assistant messages) -->
      <button
        v-if="message.role === 'assistant' && showCopy && message.content"
        class="absolute -top-1 right-2 p-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-400 hover:text-indigo-500 dark:hover:text-indigo-400 shadow-sm z-10 transition-all duration-150"
        @click="copyContent"
        title="复制"
      >
        <Check v-if="copied" :size="13" class="text-emerald-500" />
        <Copy v-else :size="13" />
      </button>

      <div
        :class="{
          'px-4 py-2.5 rounded-2xl text-[15px] leading-relaxed break-words': true,
          'rounded-br-md bg-gradient-to-br from-indigo-500 to-indigo-600 text-white shadow-sm shadow-indigo-200 dark:shadow-indigo-900/30':
            message.role === 'user',
          'rounded-bl-md bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-800 dark:text-slate-100':
            message.role === 'assistant',
        }"
      >
        <!-- User content: plain text with HTML escaping -->
        <template v-if="message.role === 'user'">
          <span v-html="sanitizeText(message.content)" />
        </template>

        <!-- Assistant content: markdown with code blocks -->
        <template v-else>
          <div
            v-for="(part, idx) in contentParts"
            :key="idx"
          >
            <div
              v-if="part.type === 'markdown'"
              class="markdown-body"
              v-html="renderHtml(part.content)"
            />
            <CodeBlock
              v-else-if="part.type === 'code'"
              :code="part.content"
              :lang="part.lang"
            />
          </div>
        </template>
      </div>

      <!-- Timestamp -->
      <p
        v-if="formattedTime"
        :class="{
          'text-[11px] mt-1': true,
          'text-right mr-1 text-slate-400 dark:text-slate-500': message.role === 'user',
          'ml-1 text-slate-400 dark:text-slate-500': message.role === 'assistant',
        }"
      >
        {{ formattedTime }}
      </p>
    </div>
  </div>
</template>
