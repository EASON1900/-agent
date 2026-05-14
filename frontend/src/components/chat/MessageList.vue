<script setup lang="ts">
import type { Message } from '@/types/chat'
import WelcomeScreen from './WelcomeScreen.vue'
import MessageItem from './MessageItem.vue'
import ThinkingIndicator from './ThinkingIndicator.vue'

interface Props {
  messages: Message[]
  loading: boolean
  error: string | null
}

defineProps<Props>()

defineEmits<{
  scroll: []
  sendHint: [hint: string]
}>()

defineExpose({})
</script>

<template>
  <div
    class="flex-1 overflow-y-auto min-h-0"
    @scroll="$emit('scroll')"
  >
    <div class="max-w-3xl mx-auto px-4 py-6 space-y-1">
      <!-- Empty state -->
      <WelcomeScreen v-if="messages.length === 0" @send-hint="$emit('sendHint', $event)" />

      <!-- Messages -->
      <template v-for="(msg, index) in messages" :key="index">
        <MessageItem
          :message="msg"
          :is-last="index === messages.length - 1"
        />
      </template>

      <!-- Thinking indicator -->
      <ThinkingIndicator v-if="loading" />

      <!-- Inline error -->
      <div
        v-if="error"
        class="text-center py-3 animate-fade-in"
      >
        <span class="text-xs text-red-500 dark:text-red-400 bg-red-50 dark:bg-red-900/20 px-3 py-1.5 rounded-lg">
          {{ error }}
        </span>
      </div>
    </div>
  </div>
</template>
