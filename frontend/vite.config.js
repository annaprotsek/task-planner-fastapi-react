import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Проксі: усі запити фронта на /api/... Vite перекидає на бекенд (localhost:8000).
// Тому в коді пишемо fetch('/api/tasks') — відносний шлях, і CORS не заважає.
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/api': 'http://localhost:8000',
    },
  },
})
