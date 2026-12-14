import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

const local = {
  host: '127.0.0.1',
  port: 5173,
  strictPort: true,
  proxy: {
    '^/api/v1/(health/live|auth/(login|me|logout))$': 'http://127.0.0.1:8000',
  },
}

export default defineConfig({
  server: local,
  preview: local,
  plugins: [react(), tailwindcss()],
})
