<template>
  <div class="container">
    <canvas ref="canvasRef" class="snow-canvas"></canvas>

    <!-- 三行逐行动画 -->
    <h1>
      <span>随风</span>
      <span>而行</span>
      <span>自成篇章</span>
    </h1>

    <div class="hero-loader" aria-hidden="true">
      <span class="paw-dust"></span>
      <div class="running-cat"></div>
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

/* 首页标题下的奔跑小猫 */
/* 跑姿改绘自 LuizMelo 的 Pet Cat Pack（https://luizmelo.itch.io/pet-cat-pack）。 */
.hero-loader {
  position: relative;
  z-index: 1;
  margin-top: 34px;
  width: 152px;
  height: 96px;
  pointer-events: none;
  --cat-stride: 560ms;
}

// 两缕像素光从尾尖错开飘出，随步幅向后变短、淡去。
.hero-loader::before,
.hero-loader::after {
  content: '';
  position: absolute;
  left: 14px;
  top: 45%;
  width: 10px;
  height: 3px;
  background: #f2c58d;
  box-shadow: -6px 2px 0 -0.5px #e8aa71;
  transform-origin: right center;
  opacity: 0;
  animation: cat-trail var(--cat-stride) linear infinite;
}

.hero-loader::after {
  left: 22px;
  top: 40%;
  width: 6px;
  height: 2px;
  background: #ffe3a8;
  box-shadow: -7px -3px 0 #e9b981;
  animation-delay: calc(var(--cat-stride) * -0.5);
}

// 第 1 帧后爪蹬地，第 5 帧前爪落地。尘粒从各自的触地点向后散开。
.paw-dust::before,
.paw-dust::after {
  content: '';
  position: absolute;
  left: 44px;
  bottom: 2px;
  width: 3px;
  height: 3px;
  background: #e9c99c;
  opacity: 0;
  animation: paw-scuff var(--cat-stride) linear infinite;
}

.paw-dust::after {
  left: 120px;
  width: 2px;
  height: 2px;
  animation-delay: calc(var(--cat-stride) * -.5);
}

@keyframes paw-scuff {
  0%, 50%, 100% { opacity: 0; }
  0% {
    transform: translate(0, 0);
    box-shadow: -2px 0 #bba384, 2px 0 #efd8b5;
  }
  8% { opacity: .8; }
  28% {
    opacity: .55;
    transform: translate(-12px, -5px);
    box-shadow: -5px 2px #bba384, 4px -2px #efd8b5;
  }
  50%, 100% {
    transform: translate(-23px, -2px);
    box-shadow: -8px 1px #bba384, 7px -3px #efd8b5;
  }
}

.running-cat {
  width: 100%;
  height: 100%;
  background: url('@/assets/calico-run.png') no-repeat left center / 800% 100%;
  image-rendering: pixelated;
  position: relative;
  z-index: 1;
  animation: cat-stride var(--cat-stride) steps(8, end) infinite;
}

@keyframes cat-trail {
  0%   { opacity: 0; transform: translate(0, 0) scaleX(.6); }
  20%  { opacity: .75; transform: translate(-6px, 1px) scaleX(1); }
  65%  { opacity: .42; transform: translate(-23px, -2px) scaleX(.75); }
  100% { opacity: 0; transform: translate(-36px, -5px) scaleX(.25); }
}

@keyframes cat-stride {
  from { background-position-x: 0; }
  to { background-position-x: calc(100% * 8 / 7); }
}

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
  .paw-dust::before,
  .paw-dust::after,
  .hero-loader::before,
  .hero-loader::after {
    content: none;
    animation: none;
  }

  .running-cat {
    animation: none;
    background-position-x: 100%;
  }
  h1 span {
    animation: none !important;
    transform: none;
    opacity: 1;
    clip-path: none;
  }
  .snow-canvas {
    display: none;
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