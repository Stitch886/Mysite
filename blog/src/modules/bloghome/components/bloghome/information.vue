<template>
  <div class="info-card">
    <!-- 头像 -->
    <div class="avatar-wrapper">
      <!-- 骨架层 -->
      <div :class="['skeleton-avatar', { 'skeleton-hidden': avatarLoaded }]"></div>
      <!-- 真实头像 -->
      <img class="avatar" :class="{ 'avatar-visible': avatarLoaded }" src="@/assets/natsume/calico-on-book.webp" loading="lazy" alt="戴着铃铛的三花猫趴在线装书上打盹"
        @load="avatarLoaded = true" @error="avatarLoaded = true" />
    </div>
    <!-- 昵称 -->
    <div class="name">JawStitch</div>
    <!-- 分割线 -->
    <div class="divider"></div>
    <!-- 签名 -->
    <div class="bio">写代码，也记录山海日常。</div>
    <!-- 社交图标 -->
    <ul class="wrapper">
      <a href="https://github.com" target="_blank" rel="noopener noreferrer" class="icon github">
        <span class="tooltip">GitHub</span>
        <svg xmlns="http://www.w3.org/2000/svg" width="1.4em" height="1.4em" viewBox="0 0 24 24">
          <path d="M0 0h24v24H0z" fill="none" />
          <path fill="currentColor"
            d="M12 2.247a10 10 0 0 0-3.162 19.487c.5.088.687-.212.687-.475c0-.237-.012-1.025-.012-1.862c-2.513.462-3.163-.613-3.363-1.175a3.64 3.64 0 0 0-1.025-1.413c-.35-.187-.85-.65-.013-.662a2 2 0 0 1 1.538 1.025a2.137 2.137 0 0 0 2.912.825a2.1 2.1 0 0 1 .638-1.338c-2.225-.25-4.55-1.112-4.55-4.937a3.9 3.9 0 0 1 1.025-2.688a3.6 3.6 0 0 1 .1-2.65s.837-.262 2.75 1.025a9.43 9.43 0 0 1 5 0c1.912-1.3 2.75-1.025 2.75-1.025a3.6 3.6 0 0 1 .1 2.65a3.87 3.87 0 0 1 1.025 2.688c0 3.837-2.338 4.687-4.562 4.937a2.37 2.37 0 0 1 .674 1.85c0 1.338-.012 2.413-.012 2.75c0 .263.187.575.687.475A10.005 10.005 0 0 0 12 2.247" />
        </svg>
      </a>
      <router-link to="/articles" class="icon">
        <span class="tooltip">文章</span>
        <svg xmlns="http://www.w3.org/2000/svg" width="1.25em" height="1.25em" viewBox="0 0 24 24">
          <path fill="currentColor" d="M5 21q-.825 0-1.412-.587T3 19V5q0-.825.588-1.412T5 3h14q.825 0 1.413.588T21 5v14q0 .825-.587 1.413T19 21zm2-4h7v-2H7zm0-4h10v-2H7zm0-4h10V7H7z" />
        </svg>
      </router-link>
      <router-link to="/about" class="icon">
        <span class="tooltip">关于</span>
        <svg xmlns="http://www.w3.org/2000/svg" width="1.25em" height="1.25em" viewBox="0 0 24 24">
          <path fill="currentColor" d="M13 9h-2V7h2m0 10h-2v-6h2m-1-9A10 10 0 0 0 2 12a10 10 0 0 0 10 10a10 10 0 0 0 10-10A10 10 0 0 0 12 2" />
        </svg>
      </router-link>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const avatarLoaded = ref(false)
</script>

<style scoped>
.info-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 16px 16px;
  border-radius: 16px;
  background: linear-gradient(135deg,
      rgba(246, 243, 236, 0.88),
      rgba(214, 228, 215, 0.78),
      rgba(218, 226, 234, 0.76));
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  width: 100%;
}

/* ===== 头像 ===== */
.avatar-wrapper {
  position: relative;
  /* 为骨架层提供定位基准 */
  width: 100%;
  max-width: calc(360px * var(--ui-scale, 1));
  aspect-ratio: 1 / 1;
  border-radius: 12px;
  overflow: hidden;
  padding: 0;
  background: linear-gradient(135deg, #e7d9c2, #b8cfb2);
  flex-shrink: 0;
  margin-bottom: 4px;
}

/* 头像骨架层 */
.skeleton-avatar {
  position: absolute;
  inset: 0;
  z-index: 2;
  background: linear-gradient(90deg,
      #e0e0e0 25%,
      #f5f5f5 50%,
      #e0e0e0 75%);
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
  opacity: 1;
  transition: opacity 0.4s ease;
  border-radius: 12px;
  pointer-events: none;
}

.skeleton-hidden {
  opacity: 0;
}

/* 真实头像 */
.avatar {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border: none;
  opacity: 0;
  transition: opacity 0.4s ease;
}

.avatar-visible {
  opacity: 1;
}

/* 骨架动画定义（与其他组件统一） */
@keyframes skeleton-shimmer {
  0% {
    background-position: 200% 0;
  }

  100% {
    background-position: -200% 0;
  }
}

/* ===== 昵称 ===== */
.name {
  font-size: 18px;
  font-weight: normal;
  color: #1a1a1a;
  font-family: 'YouSheBiaoTiHei', '优设标题黑', sans-serif;
}

/* ===== 分割线 ===== */
.divider {
  width: 40px;
  height: 2px;
  background: linear-gradient(90deg, #a82824, #d59511);
  border-radius: 1px;
  margin: 4px 0;
}

/* ===== 签名 ===== */
.bio {
  font-size: 14px;
  color: #6b7280;
  text-align: center;
  font-family: 'YouSheBiaoTiHei', '优设标题黑', sans-serif;
}

/* ===== 社交图标 ===== */
.wrapper {
  display: inline-flex;
  list-style: none;
  height: auto;
  width: 100%;
  font-family: "Poppins", sans-serif;
  justify-content: center;
  margin-top: 2px;
}

.wrapper .icon {
  position: relative;
  background: #fff;
  border-radius: 50%;
  margin: 10px;
  width: 50px;
  height: 50px;
  font-size: 18px;
  display: flex;
  justify-content: center;
  align-items: center;
  flex-direction: column;
  box-shadow: 0 10px 10px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: all 0.2s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  color: #1a1a1a;
  text-decoration: none;
}

.wrapper .tooltip {
  position: absolute;
  top: 0;
  font-size: 14px;
  background: #fff;
  color: #fff;
  padding: 5px 8px;
  border-radius: 5px;
  box-shadow: 0 10px 10px rgba(0, 0, 0, 0.1);
  opacity: 0;
  pointer-events: none;
  transition: all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55);
  white-space: nowrap;
}

.wrapper .tooltip::before {
  position: absolute;
  content: "";
  height: 8px;
  width: 8px;
  background: #fff;
  bottom: -3px;
  left: 50%;
  transform: translate(-50%) rotate(45deg);
  transition: all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55);
}

.wrapper .icon:hover .tooltip {
  top: -45px;
  opacity: 1;
  visibility: visible;
  pointer-events: auto;
}

.wrapper .icon:hover span,
.wrapper .icon:hover .tooltip {
  text-shadow: 0px -1px 0px rgba(0, 0, 0, 0.1);
}

.wrapper .github:hover,
.wrapper .github:hover .tooltip,
.wrapper .github:hover .tooltip::before,

.wrapper .Steam:hover,
.wrapper .Steam:hover .tooltip,
.wrapper .Steam:hover .tooltip::before,

.wrapper .bilibili:hover,
.wrapper .bilibili:hover .tooltip,
.wrapper .bilibili:hover .tooltip::before,

.wrapper .xiaoheihe:hover,
.wrapper .xiaoheihe:hover .tooltip,
.wrapper .xiaoheihe:hover .tooltip::before {
  background: #222;
  color: #fff;
}

</style>
