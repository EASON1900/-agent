import { ref, watch, nextTick, type Ref } from 'vue'

export function useScrollToBottom(containerRef: Ref<HTMLElement | null>, trigger: Ref<unknown>) {
  const isNearBottom = ref(true)

  function onScroll() {
    const el = containerRef.value
    if (!el) return
    isNearBottom.value = el.scrollHeight - el.scrollTop - el.clientHeight < 80
  }

  async function scrollToBottom(smooth = true) {
    await nextTick()
    const el = containerRef.value
    if (!el) return
    el.scrollTo({
      top: el.scrollHeight,
      behavior: smooth ? 'smooth' : 'auto',
    })
  }

  watch(trigger, () => {
    if (isNearBottom.value) {
      scrollToBottom(true)
    }
  })

  return { isNearBottom, onScroll, scrollToBottom }
}
