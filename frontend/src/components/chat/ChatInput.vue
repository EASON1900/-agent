<script setup lang="ts">
import { ref, watch, nextTick } from 'vue'
import { ArrowUp, Square } from 'lucide-vue-next'

interface Props {
  loading: boolean
}

const props = defineProps<Props>()

const emit = defineEmits<{
  send: [text: string]
  stop: []
}>()

const text = ref('')
const textareaRef = ref<HTMLTextAreaElement | null>(null)

function autoResize() {
  nextTick(() => {
    const el = textareaRef.value
    if (!el) return
    el.style.height = 'auto'
    el.style.height = Math.min(el.scrollHeight, 120) + 'px'
  })
}

function handleSend() {
  const trimmed = text.value.trim()
  if (!trimmed || props.loading) return
  emit('send', trimmed)
  text.value = ''
  nextTick(autoResize)
}

function handleKeydown(e: KeyboardEvent) {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault()
    handleSend()
  }
}

function focus() {
  textareaRef.value?.focus()
}

watch(text, autoResize)

defineExpose({ focus })
</script>

<template>
  <div class="flex-shrink-0 border-t border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 px-4 py-3">
    <div class="max-w-3xl mx-auto">
      <div
        :class="{
          'flex items-end gap-2 bg-slate-100 dark:bg-slate-800 rounded-2xl px-3 py-2 border-2 transition-all duration-200': true,
          'border-transparent focus-within:border-indigo-500/40 focus-within:bg-white dark:focus-within:bg-slate-850 focus-within:ring-4 focus-within:ring-indigo-500/8': !loading,
        }"
      >
        <textarea
          ref="textareaRef"
          v-model="text"
          :disabled="loading"
          class="flex-1 bg-transparent border-none outline-none resize-none text-[15px] leading-relaxed text-slate-800 dark:text-slate-100 placeholder-slate-400 dark:placeholder-slate-500 py-1.5 px-1 font-sans"
          placeholder="输入您的问题，Enter 发送，Shift+Enter 换行"
          rows="1"
          @keydown="handleKeydown"
        />

        <!-- Stop button (during streaming) -->
        <button
          v-if="loading"
          class="w-9 h-9 flex items-center justify-center rounded-xl bg-red-500 hover:bg-red-600 text-white transition-all duration-200 flex-shrink-0 active:scale-95"
          @click="emit('stop')"
          title="停止生成"
        >
          <Square :size="15" fill="currentColor" />
        </button>

        <!-- Send button -->
        <button
          v-else
          :disabled="!text.trim()"
          class="w-9 h-9 flex items-center justify-center rounded-xl bg-indigo-500 hover:bg-indigo-600 text-white transition-all duration-200 flex-shrink-0 active:scale-95 disabled:bg-slate-300 dark:disabled:bg-slate-700 disabled:cursor-not-allowed"
          @click="handleSend"
          title="发送"
        >
          <ArrowUp :size="18" />
        </button>
      </div>

      <p class="text-[11px] text-slate-400 dark:text-slate-500 text-center mt-2">
        畅扫机器人智能客服 · AI 生成内容仅供参考
      </p>
    </div>
  </div>
</template>
