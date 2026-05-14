import { ref, watchEffect } from 'vue'

const STORAGE_KEY = 'theme-preference'

type Theme = 'light' | 'dark' | 'system'

export function useTheme() {
  const theme = ref<Theme>(
    (localStorage.getItem(STORAGE_KEY) as Theme) || 'system'
  )

  function applyTheme(t: Theme) {
    const root = document.documentElement
    const isDark =
      t === 'dark' ||
      (t === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches)

    root.classList.toggle('dark', isDark)
  }

  watchEffect(() => {
    applyTheme(theme.value)
  })

  // Listen for system theme changes when in 'system' mode
  if (typeof window !== 'undefined') {
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => {
      if (theme.value === 'system') {
        applyTheme('system')
      }
    })
  }

  function setTheme(t: Theme) {
    theme.value = t
    localStorage.setItem(STORAGE_KEY, t)
  }

  function toggleTheme() {
    // system -> light -> dark -> system
    const next: Record<Theme, Theme> = { system: 'light', light: 'dark', dark: 'system' }
    setTheme(next[theme.value])
  }

  return { theme, setTheme, toggleTheme, applyTheme }
}
