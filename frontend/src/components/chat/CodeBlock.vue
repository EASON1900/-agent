<script setup lang="ts">
import { ref } from 'vue'
import { Copy, Check } from 'lucide-vue-next'
import hljs from 'highlight.js'

interface Props {
  code: string
  lang?: string
}

const props = defineProps<Props>()

const copied = ref(false)

const displayLang = props.lang || 'text'

const highlighted = hljs.getLanguage(displayLang)
  ? hljs.highlight(props.code, { language: displayLang }).value
  : hljs.highlightAuto(props.code).value

async function copyCode() {
  try {
    await navigator.clipboard.writeText(props.code)
    copied.value = true
    setTimeout(() => { copied.value = false }, 2000)
  } catch {
    // fallback
  }
}
</script>

<template>
  <div class="my-3 rounded-xl border border-slate-200 dark:border-slate-700 overflow-hidden bg-slate-50 dark:bg-slate-900">
    <!-- Code header -->
    <div class="flex items-center justify-between px-4 py-1.5 bg-slate-100 dark:bg-slate-800 border-b border-slate-200 dark:border-slate-700">
      <span class="text-xs font-medium text-slate-500 dark:text-slate-400 font-mono">
        {{ displayLang }}
      </span>
      <button
        class="flex items-center gap-1 px-2 py-0.5 text-xs text-slate-400 hover:text-indigo-500 dark:hover:text-indigo-400 rounded-md hover:bg-slate-200 dark:hover:bg-slate-700 transition-colors"
        @click="copyCode"
      >
        <Check v-if="copied" :size="12" class="text-emerald-500" />
        <Copy v-else :size="12" />
        <span>{{ copied ? '已复制' : '复制' }}</span>
      </button>
    </div>
    <!-- Code content -->
    <pre class="overflow-x-auto px-4 py-3 m-0 text-[13px] leading-relaxed font-mono text-slate-800 dark:text-slate-200 bg-transparent"><code v-html="highlighted" /></pre>
  </div>
</template>
