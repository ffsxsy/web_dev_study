/**
 * 应用全局状态管理
 * 管理语言、主题等全局状态
 */

import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore('app', () => {
  // 当前语言（'zh-CN' | 'en-US'）
  const locale = ref<string>('zh-CN')

  // 设置语言
  const setLocale = (lang: string) => {
    locale.value = lang
    localStorage.setItem('locale', lang)
  }

  // 初始化语言（从localStorage读取或使用浏览器语言）
  const initLocale = () => {
    const savedLocale = localStorage.getItem('locale')
    if (savedLocale) {
      locale.value = savedLocale
    } else {
      // 使用浏览器语言
      const browserLang = navigator.language || 'zh-CN'
      locale.value = browserLang.startsWith('zh') ? 'zh-CN' : 'en-US'
      localStorage.setItem('locale', locale.value)
    }
  }

  return {
    locale,
    setLocale,
    initLocale,
  }
})

