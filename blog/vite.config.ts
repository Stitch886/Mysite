import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueDevTools from 'vite-plugin-vue-devtools'

/*
 * export function defineConfig(config) {
 * return config
 * }
 */
export default defineConfig({
  base: '/',
  plugins: [
    vue(),
    vueDevTools(),
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },
  server: {
    port: process.env.PORT ? Number(process.env.PORT) : 5173,
    host: true,
    // 代理拦截动态请求到 Django 5.2 开发服务器（保留原始 Host 以便 OAuth 回调与 Cookie 域一致）
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: false
      },
      '/admin': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: false
      },
      '/accounts': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: false
      },
      '/media': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: false
      },
      '/static': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: false
      }
    },
  },
  build: {
    sourcemap: false,
    assetsInlineLimit: 4096,
    chunkSizeWarningLimit: 1500,
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules')) {
            if (id.includes('markdown-it') || id.includes('highlight.js')) {
              return 'vendor-markdown'
            }
            if (id.includes('vue') || id.includes('vue-router') || id.includes('pinia')) {
              return 'vendor-vue'
            }
            if (id.includes('axios')) {
              return 'vendor-utils'
            }
          }
        },
        chunkFileNames: 'assets/js/[name]-[hash].js',
        entryFileNames: 'assets/js/[name]-[hash].js',
        assetFileNames: 'assets/[ext]/[name]-[hash].[ext]'
      }
    }
  }
})