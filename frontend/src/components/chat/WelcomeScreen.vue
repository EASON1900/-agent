<script setup lang="ts">
import { Bot } from 'lucide-vue-next'
import HintChips from './HintChips.vue'

const emit = defineEmits<{
  sendHint: [hint: string]
}>()
</script>

<template>
  <div class="flex flex-col items-center justify-center py-12 px-4 text-center min-h-[60vh]">
    <!-- Animated welcome icon -->
    <div class="mb-6 relative">
      <div class="w-20 h-20 rounded-2xl bg-gradient-to-br from-indigo-400 to-purple-500 flex items-center justify-center shadow-lg shadow-indigo-200/60 dark:shadow-indigo-900/30 animate-pulse" style="animation-duration: 3s;">
        <Bot :size="36" class="text-white" />
      </div>
      <div class="absolute -top-1 -right-1 w-6 h-6 rounded-full bg-emerald-400 border-2 border-white dark:border-slate-900 flex items-center justify-center">
        <div class="w-2.5 h-2.5 rounded-full bg-white" />
      </div>
    </div>

    <h2 class="text-xl font-semibold text-slate-800 dark:text-slate-100 mb-2">
      您好！我是畅扫智能客服
    </h2>
    <p class="text-sm text-slate-500 dark:text-slate-400 mb-8 max-w-sm">
      在线解答扫地机器人相关问题，支持多轮对话和上下文记忆
    </p>

    <!-- Quick hints -->
    <div class="max-w-md w-full">
      <p class="text-xs text-slate-400 dark:text-slate-500 mb-3">试试这些问题</p>
      <HintChips
        :hints="[
          '大户型适合什么扫地机器人？',
          '扫地机器人如何保养？',
          '机器人迷路了怎么办？',
          '耗材多久更换一次？',
          '帮我生成我的使用报告',
        ]"
        @select="emit('sendHint', $event)"
      />
    </div>
  </div>
</template>
