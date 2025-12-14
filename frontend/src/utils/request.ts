/**
 * Axios请求封装
 * 配置请求拦截器、响应拦截器，统一处理错误
 */

import axios from 'axios'
import type { AxiosInstance, AxiosError, InternalAxiosRequestConfig, AxiosResponse } from 'axios'
import type { ApiResponse, ApiErrorResponse } from '@/types/api'

// 创建axios实例
const service: AxiosInstance = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 30000, // 30秒超时
  headers: {
    'Content-Type': 'application/json',
  },
})

// 请求拦截器
service.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    // 从localStorage获取token
    const token = localStorage.getItem('token')
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error: AxiosError) => {
    console.error('请求错误:', error)
    return Promise.reject(error)
  }
)

// 响应拦截器
service.interceptors.response.use(
  (response: AxiosResponse<ApiResponse>) => {
    // 如果响应数据格式为 { data: ... }，直接返回data
    if (response.data && 'data' in response.data) {
      return response as unknown as AxiosResponse<ApiResponse>
    }
    // 否则返回整个响应数据
    return response
  },
  (error: AxiosError<ApiErrorResponse>) => {
    // 处理错误响应
    if (error.response) {
      const { status, data } = error.response

      // 401未授权，清除token并跳转到登录页
      if (status === 401) {
        localStorage.removeItem('token')
        // TODO: 跳转到登录页（后续步骤实现）
        // router.push('/login')
      }

      // 返回错误信息
      const errorMessage = data?.message || error.message || '请求失败'
      const errorCode = data?.error_code || `HTTP_${status}`

      console.error('响应错误:', {
        status,
        error_code: errorCode,
        message: errorMessage,
        details: data?.details,
      })

      // 返回统一的错误格式
      return Promise.reject({
        error_code: errorCode,
        message: errorMessage,
        details: data?.details,
        status,
      })
    }

    // 网络错误或其他错误
    console.error('请求失败:', error.message)
    return Promise.reject({
      error_code: 'NETWORK_ERROR',
      message: error.message || '网络错误，请检查网络连接',
    })
  }
)

export default service

