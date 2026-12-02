import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export interface AlbumPhoto {
  id?: number | string
  title: string
  url: string
}

export interface AlbumItem {
  id: number | string
  theme?: string
  title: string
  cover: string
  photos: AlbumPhoto[]
}

export interface HomeSliderImage {
  id?: number | string
  url: string
  description?: string
}

const DEFAULT_HOME_IMAGES: HomeSliderImage[] = [
  { url: '/natsume/album-spring.svg', description: '八原之春 · 樱风拂溪桥' },
  { url: '/natsume/album-summer.jpg', description: '盛夏铁道 · 晴空与积雨云' },
  { url: '/natsume/album-autumn.svg', description: '秋日参道 · 红叶与石地藏' },
  { url: '/natsume/album-winter.svg', description: '冬暮暖灯 · 藤原宅初雪' },
]

const DEFAULT_ALBUMS: AlbumItem[] = [
  {
    id: 'views',
    theme: 'views',
    title: '八原四季',
    cover: '/natsume/album-summer.jpg',
    photos: [
      { title: '春 · 樱风拂溪桥', url: '/natsume/album-spring.svg' },
      { title: '夏 · 晴空与铁道', url: '/natsume/album-summer.jpg' },
      { title: '秋 · 红叶石地藏', url: '/natsume/album-autumn.svg' },
      { title: '冬 · 藤原宅初雪', url: '/natsume/album-winter.svg' },
    ],
  },
  {
    id: 'holiday',
    theme: 'holiday',
    title: '纸墨茶香',
    cover: '/natsume/cover-yuujinchou.jpg',
    photos: [
      { title: '缘侧 · 线装友人帐', url: '/natsume/cover-yuujinchou.jpg' },
      { title: '晴日 · 绿竹与远山', url: '/natsume/cover-bamboo.jpg' },
    ],
  },
  {
    id: 'persons',
    theme: 'persons',
    title: '守望与伴',
    cover: '/natsume/player-cover.svg',
    photos: [
      { title: '夏夜 · 窗畔望新月', url: '/natsume/player-cover.svg' },
      { title: '幽谷 · 林间灵狐影', url: '/natsume/cosmic-spirit.svg' },
    ],
  },
  {
    id: 'custom',
    theme: 'custom',
    title: '微光参道',
    cover: '/natsume/album-spring.svg',
    photos: [
      { title: '樱舞 · 溪岸石灯', url: '/natsume/album-spring.svg' },
      { title: '秋暮 · 林间红叶阶', url: '/natsume/album-autumn.svg' },
      { title: '冬夜 · 暖灯照瑞雪', url: '/natsume/album-winter.svg' },
    ],
  },
]

export const useAlbumStore = defineStore('albums', () => {
  const albums = ref<AlbumItem[]>(DEFAULT_ALBUMS)
  const homeImages = ref<HomeSliderImage[]>(DEFAULT_HOME_IMAGES)
  const loaded = ref(false)
  let inflight: Promise<void> | null = null

  async function loadAlbums(force = false): Promise<void> {
    if (loaded.value && !force) return
    if (inflight && !force) return inflight

    inflight = axios
      .get('/api/albums')
      .then((res) => {
        if (!res.data?.success) return
        if (Array.isArray(res.data.data)) {
          albums.value = res.data.data.map((album: any) => ({
            id: album.id,
            theme: typeof album.theme === 'string' ? album.theme : '',
            title: String(album.title || '未命名画册'),
            cover: String(album.cover || '/natsume/album-summer.jpg'),
            photos: Array.isArray(album.photos)
              ? album.photos.map((p: any) => ({
                  id: p.id,
                  title: String(p.title || ''),
                  url: String(p.url || ''),
                })).filter((p: AlbumPhoto) => Boolean(p.url))
              : [],
          }))
        }
        if (Array.isArray(res.data.homeSlider)) {
          homeImages.value = res.data.homeSlider
            .map((p: any) => ({
              id: p.id,
              url: String(p.url || ''),
              description: String(p.description || ''),
            }))
            .filter((p: HomeSliderImage) => Boolean(p.url))
        }
        loaded.value = true
      })
      .catch((err) => {
        console.warn('[Albums] 获取相册配置失败，使用默认主题画册:', err)
      })
      .finally(() => {
        inflight = null
      })

    return inflight
  }

  return {
    albums,
    homeImages,
    loaded,
    loadAlbums,
  }
})
