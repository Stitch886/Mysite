<template>
  <div class="container">
    <canvas ref="canvasRef" class="snow-canvas"></canvas>

    <!-- 三行逐行动画 -->
    <h1>
      <span>随风</span>
      <span>而行</span>
      <span>自成篇章</span>
    </h1>

    <!-- 御风疾驰的猫咪 -->
    <div class="hero-loader" aria-hidden="true">
      <div class="cat-runner">
        <svg class="cat-svg" viewBox="0 0 128 70" width="114" height="62" fill="none">
          <!-- 速度尾流 -->
          <path class="wind-tail" d="M2 30 H24 M6 38 H28 M10 46 H30" stroke="rgba(255, 245, 215, 0.75)" stroke-width="2.2" stroke-linecap="round" />

          <!-- 飞扬长尾 -->
          <path class="cat-tail" d="M36 33 C22 25 14 14 20 8 C24 5 29 9 28 16 C27 22 33 27 40 29" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" />

          <!-- 后腿（蹬地飞奔） -->
          <path class="cat-leg-hind" d="M44 38 C36 46 28 52 21 53 C18 53 18 49 22 47 C29 44 35 39 40 34 Z" fill="#ffffff" />
          <path class="cat-leg-hind-alt" d="M51 39 C46 49 41 56 36 58 C33 59 32 55 35 52 C40 48 44 43 47 36 Z" fill="rgba(255, 255, 255, 0.85)" />

          <!-- 猫身（流线型跃起姿态） -->
          <path d="M38 34 C44 23 64 21 82 27 C86 29 88 35 84 39 C72 44 50 43 38 38 Z" fill="#ffffff" />
          <!-- 三花背纹点缀 -->
          <path d="M52 25 C60 24 67 27 70 32 C63 34 55 32 52 25 Z" fill="#d98a36" opacity="0.9" />
          <path d="M43 30 C47 27 52 28 53 33 C48 35 44 34 43 30 Z" fill="#2c2c2c" opacity="0.72" />

          <!-- 前腿（向前飞跃） -->
          <path class="cat-leg-front" d="M80 34 C91 36 102 36 109 32 C112 31 113 35 109 37 C100 42 88 42 77 39 Z" fill="#ffffff" />
          <path class="cat-leg-front-alt" d="M75 37 C84 44 93 48 100 48 C103 48 103 52 98 52 C89 52 79 47 71 40 Z" fill="rgba(255, 255, 255, 0.86)" />

          <!-- 红色项圈与金色小铃铛 -->
          <path d="M81 26 C84 31 85 35 81 39" stroke="#c9362b" stroke-width="3.6" stroke-linecap="round" />
          <circle cx="85" cy="39" r="3.1" fill="#f6d57a" />

          <!-- 猫头与尖耳 -->
          <path d="M84 19 L81 7 L92 15 Z" fill="#ffffff" />
          <path d="M95 16 L101 6 L103 18 Z" fill="#ffffff" />
          <path d="M84 16 L83 10 L89 15 Z" fill="#d98a36" opacity="0.9" />
          <ellipse cx="95" cy="24" rx="12" ry="10.5" fill="#ffffff" />
          <!-- 耳侧墨纹与专注神情 -->
          <path d="M97 14 C103 15 106 19 106 23 C101 22 98 19 97 14 Z" fill="#2c2c2c" opacity="0.78" />
          <circle cx="101.5" cy="23.5" r="1.4" fill="#2c2c2c" />
          <path d="M107 25.5 Q109 25 108 27" stroke="#2c2c2c" stroke-width="1.3" stroke-linecap="round" />
          <!-- 胡须 -->
          <path d="M106 26 L115 24 M106 28 L115 29" stroke="rgba(255, 255, 255, 0.85)" stroke-width="1.1" stroke-linecap="round" />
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
  animation: catGallop 0.55s ease-in-out infinite;
  filter: drop-shadow(0 0 10px rgba(255, 241, 188, 0.45));
}

.cat-svg {
  display: block;
  overflow: visible;
}

.cat-tail {
  transform-origin: 40px 29px;
  animation: catTailWag 0.55s ease-in-out infinite alternate;
}

.cat-leg-front {
  transform-origin: 79px 36px;
  animation: catFrontStride 0.55s ease-in-out infinite;
}

.cat-leg-front-alt {
  transform-origin: 73px 38px;
  animation: catFrontStride 0.55s ease-in-out infinite reverse;
}

.cat-leg-hind {
  transform-origin: 42px 36px;
  animation: catHindStride 0.55s ease-in-out infinite;
}

.cat-leg-hind-alt {
  transform-origin: 49px 37px;
  animation: catHindStride 0.55s ease-in-out infinite reverse;
}

.wind-tail {
  animation: windPulse 0.35s linear infinite;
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
  0%, 100% { transform: translate(-50%, -48%) rotate(-1.5deg); }
  50%      { transform: translate(-50%, -56%) rotate(2deg); }
}

@keyframes catTailWag {
  from { transform: rotate(-6deg); }
  to   { transform: rotate(8deg); }
}

@keyframes catFrontStride {
  0%, 100% { transform: rotate(-7deg); }
  50%      { transform: rotate(9deg); }
}

@keyframes catHindStride {
  0%, 100% { transform: rotate(8deg); }
  50%      { transform: rotate(-8deg); }
}

@keyframes windPulse {
  0%, 100% { opacity: 0.9; transform: translateX(0); }
  50%      { opacity: 0.45; transform: translateX(-5px); }
}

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
  .cat-tail,
  .cat-leg-front,
  .cat-leg-front-alt,
  .cat-leg-hind,
  .cat-leg-hind-alt,
  .wind-tail,
  .longfazers span {
    animation: none !important;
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