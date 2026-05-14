<script setup lang="ts">
</script>

<template>
  <div class="flex items-center gap-3 py-3 animate-fade-in">
    <div class="w-8 h-8 rounded-xl bg-gradient-to-br from-emerald-400 to-teal-500 flex items-center justify-center flex-shrink-0">
      <div class="flex gap-1">
        <span class="w-1.5 h-1.5 rounded-full bg-white/90 animate-pulse-dot" />
        <span class="w-1.5 h-1.5 rounded-full bg-white/90 animate-pulse-dot" style="animation-delay: 0.2s;" />
        <span class="w-1.5 h-1.5 rounded-full bg-white/90 animate-pulse-dot" style="animation-delay: 0.4s;" />
      </div>
    </div>
    <div class="px-4 py-2.5 rounded-2xl rounded-bl-md bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700">
      <span class="text-sm text-slate-500 dark:text-slate-400 inline-flex items-center gap-2">
        AI 正在思考
        <span class="inline-flex gap-0.5">
          <span class="w-1 h-1 rounded-full bg-indigo-400 animate-pulse-dot" />
          <span class="w-1 h-1 rounded-full bg-indigo-400 animate-pulse-dot" style="animation-delay: 0.2s;" />
          <span class="w-1 h-1 rounded-full bg-indigo-400 animate-pulse-dot" style="animation-delay: 0.4s;" />
        </span>
      </span>
    </div>
  </div>
</template>
