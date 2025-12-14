/**
 * API类型定义
 * 定义API请求和响应的TypeScript类型
 */

/**
 * API成功响应格式
 */
export interface ApiResponse<T = unknown> {
  data: T
}

/**
 * API错误响应格式
 */
export interface ApiErrorResponse {
  error_code: string
  message: string
  details?: unknown
}

/**
 * 分页响应格式
 */
export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  limit: number
  pages: number
}

/**
 * HTTP请求方法
 */
export type HttpMethod = 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE'

/**
 * 请求配置
 */
export interface RequestConfig {
  url: string
  method?: HttpMethod
  data?: unknown
  params?: Record<string, unknown>
  headers?: Record<string, string>
}

