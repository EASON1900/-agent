<script setup lang="ts">
interface Props {
  variant?: 'primary' | 'ghost' | 'danger'
  size?: 'sm' | 'md'
  disabled?: boolean
}

withDefaults(defineProps<Props>(), {
  variant: 'primary',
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
    :class="{
      'px-5 py-2.5 text-sm font-medium rounded-xl transition-all duration-200 disabled:cursor-not-allowed inline-flex items-center justify-center gap-2': true,
      // primary
      'bg-indigo-500 text-white hover:bg-indigo-600 active:scale-[0.97] disabled:bg-indigo-300 dark:disabled:bg-indigo-800 dark:disabled:text-indigo-400':
        variant === 'primary',
      // ghost
      'bg-transparent text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 active:scale-[0.97] disabled:text-slate-400':
        variant === 'ghost',
      // danger
      'bg-red-500 text-white hover:bg-red-600 active:scale-[0.97] disabled:bg-red-300':
        variant === 'danger',
      // size
      'text-xs px-3 py-1.5 rounded-lg': size === 'sm',
    }"
    @click="emit('click', $event)"
  >
    <slot />
  </button>
</template>
