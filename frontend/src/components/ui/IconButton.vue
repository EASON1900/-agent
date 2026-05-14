<script setup lang="ts">
interface Props {
  title?: string
  size?: 'sm' | 'md' | 'lg'
  disabled?: boolean
}

withDefaults(defineProps<Props>(), {
  size: 'md',
  disabled: false,
})

const emit = defineEmits<{
  click: [e: MouseEvent]
}>()
</script>

<template>
  <button
    :disabled="disabled"
    :title="title"
    :class="{
      'inline-flex items-center justify-center rounded-xl text-slate-500 dark:text-slate-400 transition-all duration-200 disabled:opacity-40 disabled:cursor-not-allowed': true,
      'p-1.5': size === 'sm',
      'p-2': size === 'md',
      'p-2.5': size === 'lg',
    }"
    @click="emit('click', $event)"
  >
    <slot />
  </button>
</template>
