import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import './styles/main.css'
import './styles/markdown.css'

// Import highlight.js theme
import 'highlight.js/styles/github.css'
// Dark theme will be loaded conditionally

const app = createApp(App)
const pinia = createPinia()

app.use(pinia)
app.mount('#app')
