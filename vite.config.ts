// vite.config.ts
import { defineConfig } from 'vite';
import vue from '@vitejs/plugin-vue';
import path from 'path';

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, 'src'), // 别名指向src目录
      '@views': path.resolve(__dirname, 'src/views'), // 明确views目录别名
    },
  },
});