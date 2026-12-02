<template>
  <div class="container">
    <canvas ref="canvasRef" class="snow-canvas"></canvas>

    <!-- 三行逐行动画 -->
    <h1>
      <span>随风</span>
      <span>而行</span>
      <span>自成篇章</span>
    </h1>

    <!-- 御风疾驰的猫咪（4 帧真跑循环剪影） -->
    <div class="hero-loader" aria-hidden="true">
      <div class="cat-runner">
        <svg class="cat-svg" viewBox="0 0 155 88" width="128" height="72" fill="none">
          <!-- 第 1 帧：凌空飞跃 -->
          <g class="cat-frame cat-frame-1">
            <path d="M51 50 C40 58 27 64 16 65 C13 65 14 61 18 59 C28 55 38 50 45 43 Z" fill="rgba(255,255,255,0.62)"/>
            <path d="M97 46 C109 47 121 44 129 39 C132 37 133 41 129 44 C119 50 106 53 93 51 Z" fill="rgba(255,255,255,0.62)"/>
            <path d="M101 28 C88 24 74 22 61 25 C71 29 85 31 99 32 Z" fill="#d43f33"/>
            <path d="M100 30 C84 31 69 32 56 30 C67 35 83 36 100 34 Z" fill="#a82824"/>
            <path fill="#ffffff" d="M 48 43 C 38 39, 25 30, 14 18 C 10 13, 14 9, 19 13 C 28 21, 38 32, 50 36 C 64 31, 82 30, 96 34 C 100 29, 102 24, 104 19 C 103 13, 102 9, 102 7 C 105 9, 109 13, 112 16 C 114 15, 117 15, 119 16 C 120 12, 122 8, 124 6 C 125 10, 126 15, 125 20 C 129 22, 132 26, 133 30 C 134 33, 131 35, 127 36 C 123 37, 119 37, 116 39 C 113 43, 109 46, 104 48 C 115 51, 127 51, 137 47 C 141 45, 143 49, 139 52 C 126 57, 111 56, 98 51 C 83 52, 67 50, 57 50 C 47 59, 34 69, 22 73 C 18 74, 17 70, 21 67 C 31 62, 41 53, 48 43 Z"/>
            <path d="M98 33 C104 37, 111 38, 116 36" stroke="#c9362b" stroke-width="3" stroke-linecap="round" fill="none"/>
            <circle cx="113" cy="39" r="2.4" fill="#f6d57a"/>
            <path d="M124 26 Q127 24.8 128.5 26.5" stroke="#26221e" stroke-width="1.4" stroke-linecap="round" fill="none"/>
          </g>

          <!-- 第 2 帧：前爪轻点落地 -->
          <g class="cat-frame cat-frame-2">
            <path d="M51 50 C43 59 34 67 25 72 C22 74 20 70 24 67 C32 61 40 53 45 45 Z" fill="rgba(255,255,255,0.62)"/>
            <path d="M97 48 C105 55 113 62 117 69 C119 72 115 73 112 70 C107 64 100 56 93 50 Z" fill="rgba(255,255,255,0.62)"/>
            <path d="M100 28 C87 22 73 19 60 22 C70 27 84 30 98 32 Z" fill="#d43f33"/>
            <path d="M99 30 C83 29 68 29 55 26 C66 32 82 34 99 34 Z" fill="#a82824"/>
            <path fill="#ffffff" d="M 48 42 C 37 39, 25 32, 13 24 C 9 21, 11 15, 16 18 C 27 25, 38 33, 51 35 C 64 29, 81 29, 95 34 C 99 29, 102 24, 104 19 C 103 13, 102 9, 102 7 C 105 9, 109 13, 112 16 C 114 15, 117 15, 119 16 C 120 12, 122 8, 124 6 C 125 10, 126 15, 125 20 C 129 22, 132 26, 133 30 C 134 33, 131 35, 127 36 C 123 37, 119 37, 116 39 C 113 43, 108 46, 103 48 C 109 57, 113 66, 111 73 C 110 76, 106 75, 106 71 C 106 64, 102 56, 95 50 C 82 51, 67 50, 57 49 C 51 59, 44 68, 36 74 C 32 76, 30 72, 34 69 C 41 62, 46 52, 48 42 Z"/>
            <path d="M98 33 C104 37, 111 38, 116 36" stroke="#c9362b" stroke-width="3" stroke-linecap="round" fill="none"/>
            <circle cx="113" cy="39" r="2.4" fill="#f6d57a"/>
            <path d="M124 26 Q127 24.8 128.5 26.5" stroke="#26221e" stroke-width="1.4" stroke-linecap="round" fill="none"/>
          </g>

          <!-- 第 3 帧：团身弓背蓄力 -->
          <g class="cat-frame cat-frame-3">
            <path d="M62 49 C69 59 76 66 84 68 C87 69 87 64 83 62 C76 59 71 53 66 46 Z" fill="rgba(255,255,255,0.62)"/>
            <path d="M93 47 C86 56 78 64 70 67 C67 68 67 64 71 61 C78 58 84 52 89 45 Z" fill="rgba(255,255,255,0.62)"/>
            <path d="M100 26 C87 19 73 16 60 19 C70 24 84 28 98 30 Z" fill="#d43f33"/>
            <path d="M99 28 C83 26 68 25 55 21 C66 28 82 32 99 32 Z" fill="#a82824"/>
            <path fill="#ffffff" d="M 49 39 C 37 39, 25 40, 13 38 C 8 37, 9 31, 14 32 C 26 33, 38 33, 51 31 C 64 21, 81 21, 95 30 C 99 25, 102 20, 104 15 C 103 9, 102 5, 102 3 C 105 5, 109 9, 112 12 C 114 11, 117 11, 119 12 C 120 8, 122 4, 124 2 C 125 6, 126 11, 125 16 C 129 18, 132 22, 133 26 C 134 29, 131 31, 127 32 C 123 33, 119 33, 116 35 C 112 39, 108 43, 103 46 C 95 56, 86 65, 78 69 C 74 71, 72 67, 76 64 C 84 59, 90 52, 93 46 C 81 47, 70 46, 62 46 C 67 56, 75 66, 84 71 C 88 73, 86 77, 81 75 C 70 71, 59 60, 54 48 C 51 45, 50 42, 49 39 Z"/>
            <path d="M98 29 C104 33, 111 34, 116 32" stroke="#c9362b" stroke-width="3" stroke-linecap="round" fill="none"/>
            <circle cx="113" cy="35" r="2.4" fill="#f6d57a"/>
            <path d="M124 22 Q127 20.8 128.5 22.5" stroke="#26221e" stroke-width="1.4" stroke-linecap="round" fill="none"/>
          </g>

          <!-- 第 4 帧：后腿猛蹬跃起 -->
          <g class="cat-frame cat-frame-4">
            <path d="M51 48 C40 57 27 65 16 68 C12 69 13 64 17 62 C27 58 38 51 45 43 Z" fill="rgba(255,255,255,0.62)"/>
            <path d="M98 46 C110 51 122 52 131 49 C134 48 134 52 129 54 C118 58 105 56 94 50 Z" fill="rgba(255,255,255,0.62)"/>
            <path d="M101 27 C88 23 74 20 61 23 C71 27 85 30 99 31 Z" fill="#d43f33"/>
            <path d="M100 29 C84 30 69 31 56 28 C67 34 83 35 100 33 Z" fill="#a82824"/>
            <path fill="#ffffff" d="M 48 42 C 37 40, 24 34, 13 24 C 9 20, 12 15, 17 19 C 28 28, 39 33, 50 35 C 64 29, 82 29, 96 33 C 100 28, 102 23, 104 18 C 103 12, 102 8, 102 6 C 105 8, 109 12, 112 15 C 114 14, 117 14, 119 15 C 120 11, 122 7, 124 5 C 125 9, 126 14, 125 19 C 129 21, 132 25, 133 29 C 134 32, 131 34, 127 35 C 123 36, 119 36, 116 38 C 113 42, 109 45, 104 47 C 116 49, 128 47, 137 42 C 141 40, 143 44, 139 47 C 128 54, 112 54, 98 50 C 83 51, 67 50, 57 49 C 49 60, 39 71, 28 76 C 24 78, 22 74, 26 71 C 35 65, 43 54, 48 42 Z"/>
            <path d="M98 32 C104 36, 111 37, 116 35" stroke="#c9362b" stroke-width="3" stroke-linecap="round" fill="none"/>
            <circle cx="113" cy="38" r="2.4" fill="#f6d57a"/>
            <path d="M124 25 Q127 23.8 128.5 25.5" stroke="#26221e" stroke-width="1.4" stroke-linecap="round" fill="none"/>
          </g>
        </svg>
      </div>
      <div class="longfazers"><span></span><span></span><span></span><span></span></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onActivated, onBeforeUnmount, onDeactivated, onMounted, ref } from 'vue'

interface SnowOptions {
  radius: [number, number]
  speed: [number, number]
  wind: [number, number]
}

interface SnowParams {
  x: number
  y: number
  radius: number
  speed: number
  wind: number
  opacity: number
  isResized: boolean
}

type SnowItemInstance = ReturnType<typeof createSnowItem>

// 轻盈自然的下落配置
const defaultOptions: SnowOptions = {
  radius: [0.6, 2.2],
  speed: [0.4, 1.2],
  wind: [-0.3, 0.5],
}

const rand = (min: number, max: number) => min + Math.random() * (max - min)

// 安全获取有效尺寸
function getSafeSize(canvas: HTMLCanvasElement) {
  const width = canvas.offsetWidth || window.innerWidth || 375
  const height = canvas.offsetHeight || window.innerHeight || 667
  return { width, height }
}

function createSnowItem(canvas: HTMLCanvasElement, opts?: Partial<SnowOptions>) {
  const options: SnowOptions = { ...defaultOptions, ...opts }
  const { radius, speed, wind } = options
  const { width, height } = getSafeSize(canvas)

  const params: SnowParams = {
    x: rand(0, width),
    // 刚打开页面时直接铺满全屏（包括导航栏区域 0~60px 里直接就有雪花在飘）
    y: rand(0, height),
    radius: rand(radius[0], radius[1]),
    speed: rand(speed[0], speed[1]),
    wind: rand(wind[0], wind[1]),
    opacity: rand(0.18, 0.65), // 景深半透明，不抢视觉焦点
    isResized: false,
  }

  const ctx = canvas.getContext('2d') as CanvasRenderingContext2D

  const updateData = () => {
    const { width: w } = getSafeSize(canvas)
    params.x = rand(0, w)
    params.y = rand(-15, 0)
  }

  const resized = () => {
    params.isResized = true
  }

  const draw = () => {
    ctx.beginPath()
    ctx.arc(params.x, params.y, params.radius, 0, 2 * Math.PI)
    ctx.shadowColor = 'rgba(255, 226, 130, 0.7)'
    ctx.shadowBlur = 6
    ctx.fillStyle = `rgba(255, 241, 188, ${params.opacity})`
    ctx.fill()
    ctx.closePath()
  }

  const translate = () => {
    params.y += params.speed
    params.x += params.wind
  }

  const onDown = () => {
    const { width: w, height: h } = getSafeSize(canvas)
    if (params.y < h) return

    if (params.isResized) {
      updateData()
      params.isResized = false
    } else {
      // 触底刷新：从导航栏顶端边缘（-15px 到 0px）无缝滑落，直接穿透透明导航栏
      params.y = rand(-15, 0)
      params.x = rand(0, w)
    }
  }

  const update = () => {
    translate()
    onDown()
  }

  return { update, resized, draw, params }
}

const canvasRef = ref<HTMLCanvasElement | null>(null)
let raf = 0
let isRunning = false
let onResize: (() => void) | null = null
const snowflakes: SnowItemInstance[] = []

const update = () => {
  for (const el of snowflakes) el.update()
}

const draw = () => {
  const canvas = canvasRef.value
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  if (!ctx) return
  const { width, height } = getSafeSize(canvas)
  ctx.clearRect(0, 0, width, height)
  for (const el of snowflakes) el.draw()
}

const resize = () => {
  const canvas = canvasRef.value
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  if (!ctx) return

  // 尺寸大于 0 时才更新画布物理尺寸，防止被后台 0 覆盖
  if (canvas.offsetWidth > 0 && canvas.offsetHeight > 0) {
    ctx.canvas.width = canvas.offsetWidth
    ctx.canvas.height = canvas.offsetHeight
    for (const el of snowflakes) el.resized()
  }
}

const loop = () => {
  if (!isRunning) return
  if (canvasRef.value && canvasRef.value.offsetWidth > 0) {
    draw()
    update()
  }
  raf = requestAnimationFrame(loop)
}

const startAnimation = () => {
  if (isRunning) return
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  isRunning = true
  loop()
}

const stopAnimation = () => {
  isRunning = false
  cancelAnimationFrame(raf)
}

onMounted(() => {
  const canvas = canvasRef.value
  if (!canvas) return

  // 初始化 65 颗雪花
  snowflakes.length = 0
  for (let i = 0; i < 65; i++) {
    snowflakes.push(createSnowItem(canvas))
  }

  onResize = resize
  window.addEventListener('resize', resize)
  resize()
  startAnimation()
})

// Keep-Alive 激活：切回此页面时唤醒并校验散布
onActivated(() => {
  resize()
  const canvas = canvasRef.value
  if (canvas) {
    const { width, height } = getSafeSize(canvas)
    for (const item of snowflakes) {
      if (item.params.x < 10) {
        item.params.x = rand(0, width)
        item.params.y = rand(0, height)
      }
    }
  }
  startAnimation()
})

// Keep-Alive 离开：切到其他页面时停止动画，防止后台空转把坐标全累加到左上角
onDeactivated(() => {
  stopAnimation()
})

onBeforeUnmount(() => {
  stopAnimation()
  if (onResize) window.removeEventListener('resize', onResize)
  onResize = null
})
</script>

<style scoped lang="scss">
$secondary-color: #f6d57a;
$tertiary-color: #faf7f2;

.container {
  width: 100%;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  position: relative;
  background: transparent;
  margin: 0;
  padding: 0;
}

.snow-canvas {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 0;
}

/* ===== 三行逐行动画 ===== */
h1 {
  position: relative;
  z-index: 1;
  font-size: 75px;
  margin: 10px 0 0;
  padding: 0;
  text-align: center;
  font-family: 'YouSheBiaoTiHei', '优设标题黑', sans-serif;
  font-weight: normal;

  span {
    display: block;
    width: 100%;
    color: $tertiary-color;
    -webkit-clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 80%);
    clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 80%);
    transform: translateY(-50px);
    opacity: 0;
    animation-timing-function: ease;
    animation-duration: 8s;
    animation-iteration-count: infinite;
    animation-fill-mode: forwards;

    &:last-child {
      color: $secondary-color;
    }
  }
}

h1 span:nth-child(1) { animation-name: w1; }
h1 span:nth-child(2) { animation-name: w2; }
h1 span:nth-child(3) { animation-name: w3; }

/* ===== 装饰动画：御风疾驰的小猫 ===== */
.hero-loader {
  position: relative;
  z-index: 1;
  margin-top: 34px;
  width: 300px;
  height: 88px;
}

.cat-runner {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  animation: catGallop 0.48s ease-in-out infinite;
  filter: drop-shadow(0 0 12px rgba(255, 241, 188, 0.48));
}

.cat-svg {
  display: block;
  overflow: visible;
}

.cat-frame {
  opacity: 0;
}

.cat-frame-1 {
  opacity: 1;
  animation: frame1 0.48s steps(1, end) infinite;
}
.cat-frame-2 {
  animation: frame2 0.48s steps(1, end) infinite;
}
.cat-frame-3 {
  animation: frame3 0.48s steps(1, end) infinite;
}
.cat-frame-4 {
  animation: frame4 0.48s steps(1, end) infinite;
}

/* 长速度线 */
.longfazers {
  position: absolute;
  inset: 0;
  pointer-events: none;
}
.longfazers span {
  position: absolute;
  height: 2px;
  width: 22%;
  background: linear-gradient(90deg, transparent, rgba(255, 241, 188, 0.78));
  border-radius: 999px;
}
.longfazers span:nth-child(1) { top: 20%; animation: lf 0.6s linear infinite; animation-delay: -5s; }
.longfazers span:nth-child(2) { top: 42%; animation: lf2 0.8s linear infinite; animation-delay: -1s; }
.longfazers span:nth-child(3) { top: 64%; animation: lf3 0.6s linear infinite; }
.longfazers span:nth-child(4) { top: 82%; animation: lf4 0.5s linear infinite; animation-delay: -3s; }

@keyframes catGallop {
  0%, 100% { transform: translate(-50%, -54%); }
  50%      { transform: translate(-50%, -44%); }
}

@keyframes frame1 { 0%, 24.9% { opacity: 1; } 25%, 100% { opacity: 0; } }
@keyframes frame2 { 0%, 24.9% { opacity: 0; } 25%, 49.9% { opacity: 1; } 50%, 100% { opacity: 0; } }
@keyframes frame3 { 0%, 49.9% { opacity: 0; } 50%, 74.9% { opacity: 1; } 75%, 100% { opacity: 0; } }
@keyframes frame4 { 0%, 74.9% { opacity: 0; } 75%, 100% { opacity: 1; } }

@keyframes lf  { 0% { left: 180%; } 100% { left: -160%; opacity: 0; } }
@keyframes lf2 { 0% { left: 180%; } 100% { left: -160%; opacity: 0; } }
@keyframes lf3 { 0% { left: 180%; } 100% { left: -100%; opacity: 0; } }
@keyframes lf4 { 0% { left: 180%; } 100% { left: -100%; opacity: 0; } }

/* 逐行动画关键帧 */
@keyframes w1 {
  0%        { transform: translateY(-50px); opacity: 0; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 80%); }
  10%       { transform: translateY(0); opacity: 1; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 15%); }
  59%       { transform: translateY(0); opacity: 1; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 15%); }
  71%, 100% { transform: translateY(50px); opacity: 0; clip-path: polygon(100% 0, 100% -0%, 0 100%, 0 100%); }
}
@keyframes w2 {
  0%, 8%    { transform: translateY(-50px); opacity: 0; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 80%); }
  18%       { transform: translateY(0); opacity: 1; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 15%); }
  59%       { transform: translateY(0); opacity: 1; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 15%); }
  71%, 100% { transform: translateY(50px); opacity: 0; clip-path: polygon(100% 0, 100% -0%, 0 100%, 0 100%); }
}
@keyframes w3 {
  0%, 16%   { transform: translateY(-50px); opacity: 0; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 80%); }
  26%       { transform: translateY(0); opacity: 1; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 15%); }
  59%       { transform: translateY(0); opacity: 1; clip-path: polygon(100% 0, 100% 100%, 0 100%, 0 15%); }
  71%, 100% { transform: translateY(50px); opacity: 0; clip-path: polygon(100% 0, 100% -0%, 0 100%, 0 100%); }
}

@media (prefers-reduced-motion: reduce) {
  h1 span {
    animation: none !important;
    transform: none;
    opacity: 1;
    clip-path: none;
  }
  .snow-canvas {
    display: none;
  }
  .cat-runner,
  .cat-frame,
  .longfazers span {
    animation: none !important;
  }
  .cat-frame-1 {
    opacity: 1 !important;
  }
}

@media (max-width: 768px) {
  h1 {
    font-size: 40px;
    margin-top: 20px;
  }
  .hero-loader {
    margin-top: 32px;
    transform: scale(0.75);
    transform-origin: top center;
  }
}
</style>