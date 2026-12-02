import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export interface SkillGroupItem {
  id?: number
  title: string
  items: string[]
}

const DEFAULT_SKILL_GROUPS: SkillGroupItem[] = [
  { title: '前端', items: ['Vue 3', 'TypeScript', 'Vite', 'CSS'] },
  { title: '后端', items: ['Python', 'Django', 'Gunicorn', 'REST API'] },
  { title: '数据库', items: ['PostgreSQL', 'SQLite', 'Cache'] },
  { title: '工具', items: ['Git', 'VS Code', 'Linux', 'Docker'] },
]

export const useSkillStore = defineStore('skills', () => {
  const skillGroups = ref<SkillGroupItem[]>(DEFAULT_SKILL_GROUPS)
  const loaded = ref(false)
  let inflight: Promise<void> | null = null

  async function loadSkills(force = false): Promise<void> {
    if (loaded.value && !force) return
    if (inflight && !force) return inflight

    inflight = axios
      .get('/api/skills')
      .then((res) => {
        if (!res.data?.success || !Array.isArray(res.data.data)) return
        skillGroups.value = res.data.data
          .map((group: any) => ({
            id: typeof group.id === 'number' ? group.id : undefined,
            title: String(group.title || '').trim(),
            items: Array.isArray(group.items)
              ? group.items.map((item: any) => String(item || '').trim()).filter(Boolean)
              : [],
          }))
          .filter((group: SkillGroupItem) => Boolean(group.title) && group.items.length > 0)
        loaded.value = true
      })
      .catch((err) => {
        console.warn('[Skills] 获取技术栈配置失败，使用默认列表:', err)
      })
      .finally(() => {
        inflight = null
      })

    return inflight
  }

  return {
    skillGroups,
    loaded,
    loadSkills,
  }
})
