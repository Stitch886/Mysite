<template>
  <div class="album-page-wrapper">
    <Navbar :transparent="isFirstScreen" />

    <!-- 全局返回按钮  -->
    <transition name="fade">
      <button v-if="currentAlbum" class="fixed-back-btn" @click="returnToShelf">
        <span>返回</span>
      </button>
    </transition>

    <!--  视口切换区  -->
    <div class="view-container">

      <!-- 相册书架 -->
      <AlbumShelf v-if="!currentAlbum" :albums="albumsData" @select-album="handleSelectAlbum" />

      <!-- 3D 翻页书本 -->
      <BookScene v-else :sheets="sheets" :cover="currentAlbum.cover" @open-photo="handleOpenPhoto" />

    </div>

    <!--  照片详情独立弹窗  -->
    <PhotoLightbox v-if="selectedPhoto" :photo="selectedPhoto" @close="selectedPhoto = null" />
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import Navbar from '@/modules/bloghome/components/load.vue'

import AlbumShelf from './AlbumShelf.vue'
import BookScene from './BookScene.vue'
import PhotoLightbox from './PhotoLightbox.vue'

// 《夏目友人帐》八原四季与风物画册（id 对应 AlbumShelf 书脊插画主题）
const albumsData = [
  {
    id: 'views',
    title: '八原四季',
    cover: '/natsume/album-summer.jpg',
    photos: [
      { title: '春 · 樱风拂溪桥', url: '/natsume/album-spring.svg' },
      { title: '夏 · 晴空与铁道', url: '/natsume/album-summer.jpg' },
      { title: '秋 · 红叶石地藏', url: '/natsume/album-autumn.svg' },
      { title: '冬 · 藤原宅初雪', url: '/natsume/album-winter.svg' },
    ]
  },
  {
    id: 'holiday',
    title: '纸墨茶香',
    cover: '/natsume/cover-yuujinchou.jpg',
    photos: [
      { title: '缘侧 · 线装友人帐', url: '/natsume/cover-yuujinchou.jpg' },
      { title: '晴日 · 绿竹与远山', url: '/natsume/cover-bamboo.jpg' },
    ]
  },
  {
    id: 'persons',
    title: '守望与伴',
    cover: '/natsume/player-cover.svg',
    photos: [
      { title: '夏夜 · 窗畔望新月', url: '/natsume/player-cover.svg' },
      { title: '幽谷 · 林间灵狐影', url: '/natsume/cosmic-spirit.svg' },
    ]
  },
  {
    id: 'custom',
    title: '微光参道',
    cover: '/natsume/album-spring.svg',
    photos: [
      { title: '樱舞 · 溪岸石灯', url: '/natsume/album-spring.svg' },
      { title: '秋暮 · 林间红叶阶', url: '/natsume/album-autumn.svg' },
      { title: '冬夜 · 暖灯照瑞雪', url: '/natsume/album-winter.svg' },
    ]
  },
]

const isFirstScreen = ref(false)
const currentAlbum = ref(null)
const selectedPhoto = ref(null)

// 将照片转化为双页书本的数据结构
const sheets = computed(() => {
  if (!currentAlbum.value) return []

  const photos = currentAlbum.value.photos
  // 每页放 2 张照片
  const pages = []
  for (let i = 0; i < photos.length; i += 2) {
    pages.push({ type: 'grid-list', items: photos.slice(i, i + 2) })
  }

  // 每 2 页合并为一张纸
  const result = []
  for (let i = 0; i < pages.length; i += 2) {
    result.push({
      front: pages[i],
      back: pages[i + 1] || { type: 'blank' }
    })
  }
  return result
})

const handleSelectAlbum = (album) => {
  currentAlbum.value = album
}

const returnToShelf = () => {
  currentAlbum.value = null
}

const handleOpenPhoto = (photo) => {
  selectedPhoto.value = photo
}
</script>

<style scoped>
.album-page-wrapper {
  position: relative;
  width: 100%;
  min-height: 100vh;
  background-color: #FAF7F2;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='4'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='.12'/%3E%3C/svg%3E");
  overflow: hidden;
}

.album-page-wrapper::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 62vh;
  background: radial-gradient(ellipse at 50% -10%, rgba(255, 244, 224, 0.65), transparent 62%);
  pointer-events: none;
  z-index: 0;
}

.view-container {
  position: relative;
  z-index: 1;
  width: 100%;
  height: 100%;
}

.fixed-back-btn {
  position: fixed;
  top: 90px;
  left: 40px;
  width: 120px;
  height: 3em;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: #fff;
  border-radius: 4px;
  border: none;
  z-index: 1000;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
  cursor: pointer;
  transition: all 0.3s;
  font-weight: bold;
  color: #333;
}

.fixed-back-btn svg {
  margin-right: 5px;
  transition: transform 0.3s;
}

.fixed-back-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.2);
}

.fixed-back-btn:hover svg {
  transform: translateX(-4px);
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.5s;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>