<!-- src/modules/bloghome/components/about/info.vue -->
<template>
  <div ref="cardRef" class="graphic-card">
    <div class="graphic-container">
      <!-- 暗色星轨同心圆 -->
      <div class="circles gsap-scale"></div>

      <!-- SVG 发光星轨弧线 -->
      <svg class="lines-svg" viewBox="0 0 800 450">
        <path class="line-path" d="M 400 225 Q 450 142 400 36" />
        <path class="line-path" d="M 400 225 Q 550 220 650 150" />
        <path class="line-path" d="M 400 225 Q 450 320 560 350" />
        <path class="line-path" d="M 400 225 Q 350 320 240 350" />
        <path class="line-path" d="M 400 225 Q 250 220 150 150" />
        <path class="line-path" d="M 400 225 Q 350 308 400 414" />
      </svg>

      <!-- 中心奔跑的三花猫 -->
      <div class="avatar-wrapper gsap-pop float-slow">
        <div class="about-cat-runner" aria-label="奔跑的三花猫">
          <span class="paw-dust"></span>
          <div class="running-cat"></div>
        </div>
      </div>

      <div
        v-for="(icon, i) in techIcons"
        :key="icon.label"
        class="icon-node"
        :class="[`n-${i + 1}`, i % 2 ? 'float-anim-alt' : 'float-anim']"
        role="img"
        :aria-label="icon.title"
        :title="icon.title"
      >
        <img :src="icon.src" :class="{ 'mono-icon': icon.mono }" alt="" />
        <span aria-hidden="true">{{ icon.label }}</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, nextTick, ref } from 'vue'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

import llmIcon from '@/assets/tech-icons/model--foundation.svg'
import langChainIcon from '@/assets/tech-icons/langchain.svg'
import vueIcon from '@/assets/tech-icons/vue.svg'
import djangoIcon from '@/assets/tech-icons/django.png'
import agentIcon from '@/assets/tech-icons/ai-agent.svg'
import asrIcon from '@/assets/tech-icons/waveform.svg'

const techIcons = [
  { label: 'LLM', title: 'LLM 大语言模型', src: llmIcon, mono: true },
  { label: 'LangChain', title: 'LangChain 编排框架', src: langChainIcon },
  { label: 'Vue', title: 'Vue 3 前端框架', src: vueIcon },
  { label: 'Django', title: 'Django 后端框架', src: djangoIcon },
  { label: 'Agent', title: 'AI Agent 智能体', src: agentIcon, mono: true },
  { label: 'ASR', title: 'ASR 自动语音识别', src: asrIcon, mono: true },
]

gsap.registerPlugin(ScrollTrigger)
const cardRef = ref(null)
let tl = null
let refreshTimer = null

onMounted(() => {
  // SVG 线条初始化
  const paths = document.querySelectorAll('.line-path')
  paths.forEach((path) => {
    const length = path.getTotalLength()
    gsap.set(path, { strokeDasharray: length, strokeDashoffset: length })
  })

  // 创建动画时间轴
  tl = gsap.timeline({
    scrollTrigger: {
      trigger: cardRef.value,
      start: 'top 90%', // 进入视口 90% 时触发
      toggleActions: 'play none none none'
    }
  })

  tl.fromTo('.gsap-scale',
    { scale: 0.3, opacity: 0 },
    { scale: 1, opacity: 1, duration: 0.8, ease: 'back.out(1.2)' }
  )
    .fromTo('.gsap-pop',
      { scale: 0.3, rotation: -20, opacity: 0 },
      { scale: 1, rotation: 0, opacity: 1, duration: 0.6, ease: 'back.out(2)' },
      '-=0.5'
    )
    .to('.line-path', {
      strokeDashoffset: 0,
      duration: 0.9,
      ease: 'power2.inOut',
      stagger: { amount: 0.3, from: 'center' }
    }, '-=0.3')
    .fromTo('.icon-node',
      { scale: 0, opacity: 0 },
      { scale: 1, opacity: 1, duration: 0.4, stagger: 0.08, ease: 'back.out(1.5)', clearProps: 'all' },
      '-=0.6'
    )

  // 持续悬浮动画
  gsap.utils.toArray('.float-anim').forEach((node, i) => {
    gsap.to(node, {
      y: '-=8',
      rotation: '2',
      duration: 2.5 + i * 0.2,
      repeat: -1,
      yoyo: true,
      ease: 'sine.inOut',
      delay: i * 0.1,
    })
  })

  gsap.utils.toArray('.float-anim-alt').forEach((node, i) => {
    gsap.to(node, {
      y: '+=8',
      rotation: '-2',
      duration: 2.8 + i * 0.2,
      repeat: -1,
      yoyo: true,
      ease: 'sine.inOut',
      delay: i * 0.15,
    })
  })

  gsap.to('.float-slow', {
    y: '-=5',
    duration: 2,
    repeat: -1,
    yoyo: true,
    ease: 'sine.inOut',
  })

  // 核心修复：
  // 1. 下一帧刷新一次
  nextTick(() => {
    ScrollTrigger.refresh()
  })

  // 2. 等待路由过渡完成（page 过渡是 0.28s，这里给 300ms）后精确重新计算位置
  refreshTimer = setTimeout(() => {
    ScrollTrigger.refresh()

    // 如果已经在可视区内但由于特殊原因仍未触发，立即开始播放
    if (cardRef.value) {
      const rect = cardRef.value.getBoundingClientRect()
      const inView = rect.top < window.innerHeight * 0.95 && rect.bottom > 0
      if (inView && tl && tl.progress() === 0) {
        tl.play()
      }
    }
  }, 320)
})

onUnmounted(() => {
  if (refreshTimer) clearTimeout(refreshTimer)
  if (tl) {
    tl.scrollTrigger?.kill()
    tl.kill()
    tl = null
  }
})
</script>

<style scoped>
.graphic-card {
  width: 100%;
  max-width: 860px;
  margin: 20px auto;
  padding: 20px 16px;
  box-sizing: border-box;
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
}

.graphic-container {
  position: relative;
  width: 100%;
  max-width: 800px;
  aspect-ratio: 16 / 9;
  margin: 0 auto;
}

/* 宇宙星轨发光同心圆 */
.circles {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 0;
  right: 0;
  margin: auto;
  width: 320px;
  height: 320px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.04) 0%, transparent 70%);
  border: 1px dashed rgba(255, 255, 255, 0.15);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1;
}

.circles::before {
  content: '';
  width: 220px;
  height: 220px;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.1);
  position: absolute;
}

.circles::after {
  content: '';
  width: 120px;
  height: 120px;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.18);
  box-shadow: 0 0 20px rgba(255, 255, 255, 0.06);
  position: absolute;
}

/* 中心奔跑的三花猫 */
.avatar-wrapper {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 0;
  right: 0;
  margin: auto;
  z-index: 10;
  width: 150px;
  height: 150px;
  border-radius: 50%;
  box-shadow: 0 0 35px rgba(255, 255, 255, 0.16), 0 0 15px rgba(0, 0, 0, 0.85), inset 0 0 24px rgba(255, 224, 168, 0.08);
  border: 2px solid rgba(255, 255, 255, 0.35);
  overflow: hidden;
  background: radial-gradient(circle at 50% 44%, #252832 0%, #15171d 72%, #101114 100%);
  display: flex;
  align-items: center;
  justify-content: center;
}

.about-cat-runner {
  position: relative;
  width: 114px;
  height: 72px;
  pointer-events: none;
  --cat-stride: 560ms;
  flex-shrink: 0;
}

.about-cat-runner::before,
.about-cat-runner::after {
  content: '';
  position: absolute;
  left: 10px;
  top: 45%;
  width: 8px;
  height: 2.5px;
  background: #f2c58d;
  box-shadow: -5px 2px 0 -0.5px #e8aa71;
  transform-origin: right center;
  opacity: 0;
  animation: about-cat-trail var(--cat-stride) linear infinite;
}

.about-cat-runner::after {
  left: 16px;
  top: 40%;
  width: 5px;
  height: 2px;
  background: #ffe3a8;
  box-shadow: -6px -2px 0 #e9b981;
  animation-delay: calc(var(--cat-stride) * -0.5);
}

.about-cat-runner .paw-dust::before,
.about-cat-runner .paw-dust::after {
  content: '';
  position: absolute;
  left: 33px;
  bottom: 2px;
  width: 2.5px;
  height: 2.5px;
  background: #e9c99c;
  opacity: 0;
  animation: about-paw-scuff var(--cat-stride) linear infinite;
}

.about-cat-runner .paw-dust::after {
  left: 90px;
  width: 2px;
  height: 2px;
  animation-delay: calc(var(--cat-stride) * -0.5);
}

.about-cat-runner .running-cat {
  width: 100%;
  height: 100%;
  background: url('@/assets/calico-run.png') no-repeat left center / 800% 100%;
  image-rendering: pixelated;
  position: relative;
  z-index: 1;
  animation: about-cat-stride var(--cat-stride) steps(8, end) infinite;
}

@keyframes about-paw-scuff {
  0%, 50%, 100% { opacity: 0; }
  0% {
    transform: translate(0, 0);
    box-shadow: -2px 0 #bba384, 2px 0 #efd8b5;
  }
  8% { opacity: 0.8; }
  28% {
    opacity: 0.55;
    transform: translate(-10px, -4px);
    box-shadow: -4px 2px #bba384, 3px -2px #efd8b5;
  }
  50%, 100% {
    transform: translate(-18px, -2px);
    box-shadow: -6px 1px #bba384, 5px -2px #efd8b5;
  }
}

@keyframes about-cat-trail {
  0%   { opacity: 0; transform: translate(0, 0) scaleX(0.6); }
  20%  { opacity: 0.75; transform: translate(-5px, 1px) scaleX(1); }
  65%  { opacity: 0.42; transform: translate(-18px, -2px) scaleX(0.75); }
  100% { opacity: 0; transform: translate(-28px, -4px) scaleX(0.25); }
}

@keyframes about-cat-stride {
  from { background-position-x: 0; }
  to { background-position-x: calc(100% * 8 / 7); }
}

@media (prefers-reduced-motion: reduce) {
  .about-cat-runner::before,
  .about-cat-runner::after,
  .about-cat-runner .paw-dust::before,
  .about-cat-runner .paw-dust::after {
    content: none;
    animation: none;
  }
  .about-cat-runner .running-cat {
    animation: none;
    background-position-x: 100%;
  }
}

/* SVG 发光连线 */
.lines-svg {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  z-index: 2;
  pointer-events: none;
}

.line-path {
  fill: none;
  stroke: rgba(255, 255, 255, 0.45);
  stroke-width: 1.5;
  stroke-linecap: round;
}

/* 每个节点是一枚小图签；文字随图形一起显示。 */
.icon-node {
  --node-size: 64px;
  position: absolute;
  width: var(--node-size);
  height: var(--node-size);
  margin: calc(var(--node-size) / -2) 0 0 calc(var(--node-size) / -2);
  box-sizing: border-box;
  display: grid;
  align-content: center;
  justify-items: center;
  gap: 2px;
  z-index: 20;
  background: #1b1d20;
  border: 1px solid #393c41;
  border-radius: 12px;
  box-shadow: 0 3px 0 #101012;
}

.icon-node img {
  display: block;
  width: 32px;
  height: 32px;
  object-fit: contain;
}

.icon-node .mono-icon {
  filter: invert(92%);
}

.icon-node span {
  color: #ccd0d5;
  font: 10px/1.2 ui-monospace, SFMono-Regular, Menlo, monospace;
}

.n-1 {
  top: 8%;
  left: 50%;
}

.n-2 {
  top: 33.33%;
  left: 81.25%;
}

.n-3 {
  top: 77.77%;
  left: 70%;
}

.n-4 {
  top: 77.77%;
  left: 30%;
}

.n-5 {
  top: 33.33%;
  left: 18.75%;
}

.n-6 { top: 92%;    left: 50%; }

@media (max-width: 900px) {
  .circles {
    width: 180px;
    height: 180px;
  }

  .avatar-wrapper {
    width: 80px;
    height: 80px;
  }

  .about-cat-runner {
    transform: scale(0.56);
    transform-origin: center;
  }

  .icon-node {
    --node-size: 46px;
    border-radius: 9px;
    gap: 0;
  }

  .icon-node img {
    width: 27px;
    height: 27px;
  }

  .icon-node span {
    font-size: 8px;
    letter-spacing: -0.25px;
  }
}
</style>
