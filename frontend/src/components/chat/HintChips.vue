<script setup lang="ts">
interface Props {
  hints: string[]
}

defineProps<Props>()

const emit = defineEmits<{
  select: [hint: string]
}>()
</script>

<template>
  <div class="flex flex-wrap gap-2 justify-center">
    <button
      v-for="hint in hints"
      :key="hint"
      class="px-4 py-2 text-[13px] text-indigo-600 dark:text-indigo-400 bg-indigo-50 dark:bg-indigo-950/40 border border-indigo-100 dark:border-indigo-900/50 rounded-full hover:bg-indigo-100 dark:hover:bg-indigo-900/60 hover:border-indigo-300 dark:hover:border-indigo-700 transition-all duration-200 active:scale-95"
      @click="emit('select', hint)"
    >
      {{ hint }}
    </button>
  </div>
</template>
