import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export interface Article {
  id: number
  title: string
  type: string
  date: string
  readTime: string
  excerpt: string
  tags: string[]
  cover: string
  content: string
  isFeatured?: boolean
  views?: number
}

const PRELOADED_ARTICLES_KEY = 'preloaded_articles'

function readSessionArticles(): Article[] {
  try {
    const raw = sessionStorage.getItem(PRELOADED_ARTICLES_KEY)
    if (!raw) return []
    const parsed = JSON.parse(raw)
    return Array.isArray(parsed) ? parsed : []
  } catch {
    return []
  }
}

export const useArticleStore = defineStore('articles', () => {
  const articles = ref<Article[]>(readSessionArticles())
  const detailCache = ref<Record<number, Article>>({})
  const loading = ref(false)
  const loaded = ref(articles.value.length > 0)
  let inflightList: Promise<Article[]> | null = null

  async function loadArticles(force = false): Promise<Article[]> {
    if (loaded.value && !force && articles.value.length > 0) {
      return articles.value
    }
    if (inflightList && !force) {
      return inflightList
    }

    loading.value = true
    inflightList = axios
      .get('/api/articles')
      .then((res) => {
        const list = Array.isArray(res.data?.data) ? res.data.data : []
        const normalized: Article[] = list.map((item: any) => ({
          id: Number(item.id),
          title: String(item.title || ''),
          type: String(item.type || '杂谈'),
          date: String(item.date || ''),
          readTime: String(item.readTime || '5 minutes'),
          excerpt: String(item.excerpt || ''),
          tags: Array.isArray(item.tags) ? item.tags : [],
          cover: String(item.cover || '/placeholders/cover-default.svg'),
          content: String(item.content || ''),
          isFeatured: Boolean(item.isFeatured),
          views: typeof item.views === 'number' ? item.views : undefined,
        }))
        articles.value = normalized
        loaded.value = true
        try {
          sessionStorage.setItem(PRELOADED_ARTICLES_KEY, JSON.stringify(normalized))
        } catch {
          // ignore storage quota errors
        }
        return normalized
      })
      .catch((err) => {
        console.warn('[Articles] 获取文章列表失败:', err)
        return articles.value
      })
      .finally(() => {
        loading.value = false
        inflightList = null
      })

    return inflightList
  }

  async function fetchArticleById(id: number): Promise<Article | null> {
    if (detailCache.value[id]?.content) {
      return detailCache.value[id]
    }
    try {
      const res = await axios.get(`/api/articles/${id}`)
      const item = res.data?.data
      if (!item) return null
      const full: Article = {
        id: Number(item.id),
        title: String(item.title || ''),
        type: String(item.type || '杂谈'),
        date: String(item.date || ''),
        readTime: String(item.readTime || '5 minutes'),
        excerpt: String(item.excerpt || ''),
        tags: Array.isArray(item.tags) ? item.tags : [],
        cover: String(item.cover || '/placeholders/cover-default.svg'),
        content: String(item.content || ''),
        isFeatured: Boolean(item.isFeatured),
        views: typeof item.views === 'number' ? item.views : undefined,
      }
      detailCache.value[id] = full
      return full
    } catch (err) {
      console.warn(`[Articles] 获取文章 ${id} 失败:`, err)
      return null
    }
  }

  return {
    articles,
    loading,
    loaded,
    loadArticles,
    fetchArticleById,
  }
})
