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

      <!-- 正上方 (LLM) -->
      <div class="icon-node n-1 float-anim" data-label="LLM" title="LLM 大语言模型">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
          <defs>
            <linearGradient id="llmBg" x1="8" y1="6" x2="56" y2="58" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stop-color="#1e1b4b" />
              <stop offset="100%" stop-color="#0f172a" />
            </linearGradient>
            <linearGradient id="llmSpark" x1="16" y1="16" x2="48" y2="48" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stop-color="#38bdf8" />
              <stop offset="55%" stop-color="#818cf8" />
              <stop offset="100%" stop-color="#c084fc" />
            </linearGradient>
          </defs>
          <rect width="64" height="64" rx="16" fill="url(#llmBg)" />
          <circle cx="32" cy="32" r="21" stroke="rgba(129,140,248,0.28)" stroke-width="1.2" stroke-dasharray="3 3" />
          <path d="M32 13C33.4 23.8 40.2 30.6 51 32C40.2 33.4 33.4 40.2 32 51C30.6 40.2 23.8 33.4 13 32C23.8 30.6 30.6 23.8 32 13Z" fill="url(#llmSpark)" />
          <path d="M47 13C47.5 16.2 49.8 18.5 53 19C49.8 19.5 47.5 21.8 47 25C46.5 21.8 44.2 19.5 41 19C44.2 18.5 46.5 16.2 47 13Z" fill="#e0f2fe" />
          <circle cx="32" cy="32" r="3.4" fill="#ffffff" />
        </svg>
      </div>

      <!-- 右上 (LangChain) -->
      <div class="icon-node n-2 float-anim-alt" data-label="LangChain" title="LangChain 编排框架">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
          <rect width="64" height="64" rx="16" fill="#0d332e" />
          <g stroke="#2dd4bf" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round">
            <rect x="13" y="28" width="22" height="14" rx="7" transform="rotate(-35 24 35)" />
            <rect x="29" y="22" width="22" height="14" rx="7" transform="rotate(-35 40 29)" stroke="#a7f3d0" />
          </g>
          <circle cx="19" cy="18" r="3" fill="#34d399" />
          <circle cx="45" cy="46" r="3" fill="#5eead4" />
        </svg>
      </div>

      <!-- 右下 (Vue) -->
      <div class="icon-node n-3 float-anim" data-label="Vue" title="Vue 3 前端框架">
        <svg xmlns="http://www.w3.org/2000/svg" width="1.16em" height="1em" viewBox="0 0 256 221">
          <path d="M0 0h256v221H0z" fill="none" />
          <path fill="#41b883" d="M204.8 0H256L128 220.8L0 0h97.92L128 51.2L157.44 0z" />
          <path fill="#41b883" d="m0 0l128 220.8L256 0h-51.2L128 132.48L50.56 0z" />
          <path fill="#35495e" d="M50.56 0L128 133.12L204.8 0h-47.36L128 51.2L97.92 0z" />
        </svg>
      </div>

      <!-- 左下 (Django) -->
      <div class="icon-node n-4 float-anim-alt" data-label="Django" title="Django 后端框架">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
          <rect width="64" height="64" rx="16" fill="#092e20" />
          <path d="M28.5 14H35.5V44.8C31.9 45.5 29.2 45.8 26.3 45.8C17.8 45.8 13.4 41.9 13.4 34.8C13.4 27.9 18 23.6 25.1 23.6C26.3 23.6 27.3 23.7 28.5 24V14ZM28.5 29.5C27.6 29.2 26.8 29.1 25.7 29.1C22.2 29.1 20.1 31.3 20.1 34.7C20.1 38.2 22.1 40.2 25.8 40.2C26.7 40.2 27.5 40.1 28.5 40V29.5Z" fill="#ffffff" />
          <path d="M40.5 24H47.5V41.7C47.5 47.7 47 50.6 45.4 52.8C43.9 54.9 41.7 56.2 37.9 57.5L32.1 53.6C35.8 52.4 37.9 51.3 39.1 49.5C40.2 47.8 40.5 45.6 40.5 40.7V24Z" fill="#44b78b" />
          <rect x="40.5" y="14" width="7" height="6.8" rx="1.6" fill="#44b78b" />
        </svg>
      </div>

      <!-- 左上 (Agent) -->
      <div class="icon-node n-5 float-anim" data-label="Agent" title="AI Agent 智能体">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
          <defs>
            <linearGradient id="agentBg" x1="8" y1="8" x2="56" y2="56" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stop-color="#2e1065" />
              <stop offset="100%" stop-color="#172554" />
            </linearGradient>
          </defs>
          <rect width="64" height="64" rx="16" fill="url(#agentBg)" />
          <line x1="32" y1="12" x2="32" y2="19" stroke="#a78bfa" stroke-width="2.6" stroke-linecap="round" />
          <circle cx="32" cy="11" r="3" fill="#38bdf8" />
          <rect x="14" y="20" width="36" height="27" rx="10" fill="#1e293b" stroke="#c4b5fd" stroke-width="2.4" />
          <rect x="19" y="26" width="26" height="12" rx="6" fill="#090d16" />
          <circle cx="26.5" cy="32" r="2.6" fill="#38bdf8" />
          <circle cx="37.5" cy="32" r="2.6" fill="#38bdf8" />
          <path d="M26 42.5H38" stroke="#a78bfa" stroke-width="2.2" stroke-linecap="round" />
          <circle cx="11" cy="33" r="2.4" fill="#a78bfa" />
          <circle cx="53" cy="33" r="2.4" fill="#a78bfa" />
        </svg>
      </div>

      <!-- 正下方 (ASR) -->
      <div class="icon-node n-6 float-anim-alt" data-label="ASR" title="ASR 自动语音识别">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
          <defs>
            <linearGradient id="asrWave" x1="12" y1="16" x2="52" y2="48" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stop-color="#fbbf24" />
              <stop offset="100%" stop-color="#f97316" />
            </linearGradient>
          </defs>
          <rect width="64" height="64" rx="16" fill="#27190c" />
          <rect x="12" y="26" width="4" height="12" rx="2" fill="#f59e0b" opacity="0.7" />
          <rect x="19" y="20" width="4" height="24" rx="2" fill="#fbbf24" />
          <rect x="27.5" y="15" width="9" height="19" rx="4.5" fill="url(#asrWave)" />
          <path d="M23.5 31C23.5 35.7 27.3 39.5 32 39.5C36.7 39.5 40.5 35.7 40.5 31" stroke="#fde68a" stroke-width="2.4" stroke-linecap="round" />
          <line x1="32" y1="39.5" x2="32" y2="46.5" stroke="#fde68a" stroke-width="2.4" stroke-linecap="round" />
          <line x1="26" y1="47" x2="38" y2="47" stroke="#fde68a" stroke-width="2.4" stroke-linecap="round" />
          <rect x="41" y="20" width="4" height="24" rx="2" fill="#fbbf24" />
          <rect x="48" y="26" width="4" height="12" rx="2" fill="#f59e0b" opacity="0.7" />
        </svg>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, nextTick, ref } from 'vue'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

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

/* 卫星节点（默认必须可见，防止动画阻塞） */
.icon-node {
  position: absolute;
  width: 64px;
  height: 64px;
  background: #18191d;
  border-radius: 18px;
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 20;
  /* 提升层级 */
  cursor: pointer;
  opacity: 1;
  /* 默认可见兜底 */
  border: 1px solid rgba(255, 255, 255, 0.2);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.6), inset 0 1px 1px rgba(255, 255, 255, 0.3);
  transition: border-color 0.3s ease, box-shadow 0.3s ease;
}

.icon-node:hover {
  border-color: rgba(255, 255, 255, 0.8);
  box-shadow: 0 0 25px rgba(255, 255, 255, 0.45);
}

.icon-node[data-label]::after {
  content: attr(data-label);
  position: absolute;
  top: calc(100% + 7px);
  left: 50%;
  transform: translate(-50%, -4px);
  padding: 2px 8px;
  border-radius: 999px;
  background: rgba(16, 17, 20, 0.92);
  border: 1px solid rgba(255, 255, 255, 0.16);
  color: #e2e8f0;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.4px;
  white-space: nowrap;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.icon-node[data-label]:hover::after {
  opacity: 1;
  transform: translate(-50%, 0);
}

.icon-node svg {
  width: 38px;
  height: 38px;
  display: block;
}

.n-1 {
  top: 8%;
  left: 50%;
  margin-top: -32px;
  margin-left: -32px;
}

.n-2 {
  top: 33.33%;
  left: 81.25%;
  margin-top: -32px;
  margin-left: -32px;
}

.n-3 {
  top: 77.77%;
  left: 70%;
  margin-top: -32px;
  margin-left: -32px;
}

.n-4 {
  top: 77.77%;
  left: 30%;
  margin-top: -32px;
  margin-left: -32px;
}

.n-5 {
  top: 33.33%;
  left: 18.75%;
  margin-top: -32px;
  margin-left: -32px;
}

.n-6 { top: 92%;    left: 50%;    margin-top: -32px; margin-left: -32px; }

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
    width: 46px;
    height: 46px;
    border-radius: 12px;
  }

  .icon-node svg {
    width: 26px;
    height: 26px;
  }
}
</style>