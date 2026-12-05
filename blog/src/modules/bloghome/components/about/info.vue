<!-- src/modules/bloghome/components/about/info.vue -->
<template>
  <div ref="cardRef" class="showcase-card">
    <!-- 像素猫技能冲刺赛道（无外框、无光晕，直接融入暗色背景） -->
    <div
      class="cat-stage gsap-pop"
      @click="triggerCatHop"
      title="点击赛道让小猫跳跃"
    >
      <!-- 马里奥风格无框 8-bit 像素计分 HUD（纯像素点阵，顶部居中） -->
      <div class="mario-hud" aria-live="polite" :aria-label="`得分 ${score}，撞击 ${hitCount} 次`">
        <!-- 6 位宽体像素总分 -->
        <div class="pixel-score-group" :class="{ 'is-pop': scorePop }">
          <svg
            v-for="(ch, i) in scoreChars"
            :key="`s-${i}`"
            class="pixel-glyph"
            viewBox="0 0 8 8"
            shape-rendering="crispEdges"
            aria-hidden="true"
          >
            <rect
              v-for="(pt, j) in getGlyphPixels(ch)"
              :key="`ss-${j}`"
              :x="pt.x + 1"
              :y="pt.y + 1"
              width="1"
              height="1"
              fill="#000000"
            />
            <rect
              v-for="(pt, j) in getGlyphPixels(ch)"
              :key="`sf-${j}`"
              :x="pt.x"
              :y="pt.y"
              width="1"
              height="1"
              class="glyph-fill"
            />
          </svg>
        </div>

        <!-- 马里奥经典像素金币 × 撞击数 -->
        <div class="pixel-coin-group" :class="{ 'is-pop': scorePop }">
          <svg
            class="pixel-coin"
            viewBox="0 0 11 13"
            shape-rendering="crispEdges"
            aria-hidden="true"
          >
            <!-- 硬边黑色像素投影 -->
            <rect x="4" y="1" width="4" height="1" fill="#000000" opacity="0.7" />
            <rect x="3" y="2" width="6" height="1" fill="#000000" opacity="0.7" />
            <rect x="2" y="3" width="8" height="7" fill="#000000" opacity="0.7" />
            <rect x="3" y="10" width="6" height="1" fill="#000000" opacity="0.7" />
            <rect x="4" y="11" width="4" height="1" fill="#000000" opacity="0.7" />
            <!-- 外轮廓 -->
            <rect x="3" y="0" width="4" height="1" fill="#7a3e08" />
            <rect x="2" y="1" width="1" height="1" fill="#7a3e08" />
            <rect x="7" y="1" width="1" height="1" fill="#7a3e08" />
            <rect x="1" y="2" width="1" height="7" fill="#7a3e08" />
            <rect x="8" y="2" width="1" height="7" fill="#7a3e08" />
            <rect x="2" y="9" width="1" height="1" fill="#7a3e08" />
            <rect x="7" y="9" width="1" height="1" fill="#7a3e08" />
            <rect x="3" y="10" width="4" height="1" fill="#7a3e08" />
            <!-- 金币主体 -->
            <rect x="3" y="1" width="4" height="9" fill="#f7c844" />
            <rect x="2" y="2" width="6" height="7" fill="#f7c844" />
            <!-- 高光边 -->
            <rect x="3" y="1" width="2" height="1" fill="#fff3b0" />
            <rect x="2" y="2" width="1" height="6" fill="#fff3b0" />
            <!-- 右下暗面 -->
            <rect x="7" y="3" width="1" height="6" fill="#d98a16" />
            <rect x="5" y="9" width="2" height="1" fill="#d98a16" />
            <!-- 中央竖槽 -->
            <rect x="4" y="3" width="1" height="5" fill="#fff3b0" />
            <rect x="5" y="3" width="1" height="5" fill="#b8640e" />
          </svg>

          <svg
            class="pixel-glyph pixel-glyph--mul"
            viewBox="0 0 8 8"
            shape-rendering="crispEdges"
            aria-hidden="true"
          >
            <rect
              v-for="(pt, j) in getGlyphPixels('x')"
              :key="`xs-${j}`"
              :x="pt.x + 1"
              :y="pt.y + 1"
              width="1"
              height="1"
              fill="#000000"
            />
            <rect
              v-for="(pt, j) in getGlyphPixels('x')"
              :key="`xf-${j}`"
              :x="pt.x"
              :y="pt.y"
              width="1"
              height="1"
              fill="#e5dfd5"
            />
          </svg>

          <svg
            v-for="(ch, i) in hitChars"
            :key="`h-${i}`"
            class="pixel-glyph"
            viewBox="0 0 8 8"
            shape-rendering="crispEdges"
            aria-hidden="true"
          >
            <rect
              v-for="(pt, j) in getGlyphPixels(ch)"
              :key="`hs-${j}`"
              :x="pt.x + 1"
              :y="pt.y + 1"
              width="1"
              height="1"
              fill="#000000"
            />
            <rect
              v-for="(pt, j) in getGlyphPixels(ch)"
              :key="`hf-${j}`"
              :x="pt.x"
              :y="pt.y"
              width="1"
              height="1"
              class="glyph-fill"
            />
          </svg>
        </div>
      </div>
      <!-- 奔跑的三花像素猫（左侧赛道位，自动根据障碍高度起跳） -->
      <div
        class="cat-actor"
        :class="{ 'is-airborne': catY > 2 }"
        :style="{
          left: `${CAT_X_PERCENT}%`,
          transform: `translateX(-50%) translateY(${-catY}px) rotate(${catTilt}deg)`,
        }"
        aria-label="奔跑的三花猫"
      >
        <div class="about-cat-runner" :class="{ 'is-bumping': catBumping }">
          <span class="paw-dust"></span>
          <div class="running-cat"></div>
        </div>
      </div>

      <!-- 赛道上迎面奔来的技能标签障碍物（低 / 中 / 高三档高度） -->
      <div
        v-for="ob in obstacles"
        :key="ob.uid"
        class="skill-obstacle"
        :class="{ 'is-smashed': ob.hit }"
        :style="{
          left: `${ob.x}%`,
          bottom: `${ob.bottom}px`,
          '--accent': ob.accent,
        }"
      >
        <div class="ob-pill">
          <span class="ob-dot" aria-hidden="true"></span>
          <span class="ob-text">{{ ob.label }}</span>
        </div>
      </div>

      <!-- 撞击特效层：冲击光环 + 像素飞散粒子 + 飘字 -->
      <div class="fx-layer" aria-hidden="true">
        <div
          v-for="burst in bursts"
          :key="burst.id"
          class="impact-burst"
          :style="{
            left: `${burst.x}%`,
            bottom: `${burst.bottom}px`,
            '--accent': burst.accent,
          }"
        >
          <span class="impact-ring"></span>
          <span class="impact-pop">+ {{ burst.label }}</span>
          <span
            v-for="(p, idx) in burst.particles"
            :key="idx"
            class="pixel-shard"
            :style="{
              '--dx': `${p.dx}px`,
              '--dy': `${p.dy}px`,
              '--size': `${p.size}px`,
              '--color': p.color,
              '--delay': `${p.delay}ms`,
            }"
          ></span>
        </div>
      </div>

      <!-- 滚动赛道地平线与像素路标 -->
      <div class="cat-ground-line" aria-hidden="true"></div>
      <div class="track-dashes" aria-hidden="true"></div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, onUnmounted, nextTick, ref, watch } from 'vue'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'

const props = defineProps({
  skills: {
    type: Array,
    default: () => [],
  },
})

const emit = defineEmits(['hit-skill'])

const FALLBACK_SKILLS = [
  { label: 'LLM', accent: '#a78bfa' },
  { label: 'Agent', accent: '#38bdf8' },
  { label: 'LangChain', accent: '#60a5fa' },
  { label: 'Django', accent: '#44b78b' },
  { label: 'Vue', accent: '#41b883' },
  { label: 'ASR', accent: '#f3d08b' },
]

const skillPool = computed(() =>
  props.skills && props.skills.length > 0 ? props.skills : FALLBACK_SKILLS
)

gsap.registerPlugin(ScrollTrigger)

const CAT_X_PERCENT = 20
const HIT_X_PERCENT = 27.5
const OBSTACLE_SPEED = 24
const SPAWN_INTERVAL_MS = 2350
const GRAVITY = 1320

// 三档障碍高度：地面直撞(+10) / 中空小跳(+20) / 高空跃起(+30)
const HEIGHT_TIERS = [
  { name: 'low', bottom: 44, jumpPeak: 0, points: 10 },
  { name: 'mid', bottom: 84, jumpPeak: 44, points: 20 },
  { name: 'high', bottom: 122, jumpPeak: 82, points: 30 },
]
// 节奏化高低交错序列，视觉更有起伏感
const TIER_PATTERN = [0, 1, 2, 0, 2, 1]

const cardRef = ref(null)
const obstacles = ref([])
const bursts = ref([])
const catBumping = ref(false)
const catY = ref(0)
const catTilt = ref(0)
const score = ref(0)
const hitCount = ref(0)
const scorePop = ref(false)
const scoreChars = computed(() => String(score.value).padStart(6, '0').split(''))
const hitChars = computed(() => String(hitCount.value).padStart(2, '0').split(''))

// 7×7 宽体 8-bit 像素点阵字模（马里奥街机风格）
const PIXEL_FONT_ROWS = {
  '0': ['.#####.', '##...##', '##..###', '##.#.##', '###..##', '##...##', '.#####.'],
  '1': ['..###..', '.####..', '...##..', '...##..', '...##..', '...##..', '.######'],
  '2': ['.#####.', '##...##', '.....##', '..####.', '.##....', '##.....', '#######'],
  '3': ['.#####.', '##...##', '.....##', '..####.', '.....##', '##...##', '.#####.'],
  '4': ['...###.', '..####.', '.##.##.', '##..##.', '#######', '....##.', '....##.'],
  '5': ['#######', '##.....', '######.', '.....##', '.....##', '##...##', '.#####.'],
  '6': ['..####.', '.##....', '######.', '##...##', '##...##', '##...##', '.#####.'],
  '7': ['#######', '##...##', '....##.', '...##..', '..##...', '..##...', '..##...'],
  '8': ['.#####.', '##...##', '##...##', '.#####.', '##...##', '##...##', '.#####.'],
  '9': ['.#####.', '##...##', '##...##', '.######', '.....##', '....##.', '.####..'],
  'x': ['.......', '.##.##.', '..###..', '...#...', '..###..', '.##.##.', '.......'],
}

const PIXEL_GLYPHS = Object.fromEntries(
  Object.entries(PIXEL_FONT_ROWS).map(([key, rows]) => {
    const pts = []
    rows.forEach((row, y) => {
      for (let x = 0; x < row.length; x++) {
        if (row[x] === '#') pts.push({ x, y })
      }
    })
    return [key, pts]
  })
)

function getGlyphPixels(ch) {
  return PIXEL_GLYPHS[ch] || PIXEL_GLYPHS['0']
}

let tl = null
let refreshTimer = null
let rafId = 0
let lastTs = 0
let spawnAccum = 0
let nextIconIdx = 0
let nextTierIdx = 0
let uidSeq = 1
let catVy = 0
let bumpTimer = null
let scorePopTimer = null
const cleanupTimers = new Set()

function pickHeightTier(preferredIdx = null) {
  const idx = preferredIdx !== null ? preferredIdx : TIER_PATTERN[nextTierIdx++ % TIER_PATTERN.length]
  return HEIGHT_TIERS[idx % HEIGHT_TIERS.length]
}

function scheduleCleanup(fn, ms) {
  const t = setTimeout(() => {
    cleanupTimers.delete(t)
    fn()
  }, ms)
  cleanupTimers.add(t)
}

function createBurst(xPercent, bottomPx, item) {
  const id = uidSeq++
  const palette = [item.accent, '#f3d08b', '#ffffff', '#e8aa71']
  const particles = Array.from({ length: 12 }, (_, i) => {
    const angle = (-Math.PI * 0.92) + (Math.PI * 0.84) * (i / 11) + (Math.random() - 0.5) * 0.18
    const dist = 28 + Math.random() * 44
    return {
      dx: Math.round(Math.cos(angle) * dist),
      dy: Math.round(Math.sin(angle) * dist - 10),
      size: i % 3 === 0 ? 5 : 3.5,
      color: palette[i % palette.length],
      delay: Math.round(Math.random() * 45),
    }
  })

  bursts.value.push({
    id,
    x: xPercent,
    bottom: bottomPx + 16,
    label: item.label,
    accent: item.accent,
    particles,
  })

  scheduleCleanup(() => {
    bursts.value = bursts.value.filter((b) => b.id !== id)
  }, 760)
}

function triggerCatBump() {
  catBumping.value = false
  requestAnimationFrame(() => {
    catBumping.value = true
    if (bumpTimer) clearTimeout(bumpTimer)
    bumpTimer = setTimeout(() => {
      catBumping.value = false
    }, 260)
  })
}

function jumpToPeak(peakHeight) {
  if (peakHeight <= 0) return
  catVy = Math.sqrt(2 * GRAVITY * peakHeight)
}

function triggerCatHop() {
  if (catY.value > 2) return
  jumpToPeak(68)
}

function addScore(points) {
  score.value += points
  hitCount.value += 1
  scorePop.value = false
  requestAnimationFrame(() => {
    scorePop.value = true
    if (scorePopTimer) clearTimeout(scorePopTimer)
    scorePopTimer = setTimeout(() => {
      scorePop.value = false
    }, 220)
  })
}

function spawnObstacle(index) {
  const list = skillPool.value
  const item = list[index % list.length]
  if (!item) return
  const tier = pickHeightTier()
  obstacles.value.push({
    uid: uidSeq++,
    label: item.label,
    accent: item.accent || '#f3d08b',
    bottom: tier.bottom,
    jumpPeak: tier.jumpPeak,
    points: tier.points,
    jumped: false,
    x: 106,
    speed: OBSTACLE_SPEED,
    hit: false,
  })
}

function launchSkill(item) {
  if (!item?.label) return
  spawnAccum = 0
  const tier = pickHeightTier()
  obstacles.value.push({
    uid: uidSeq++,
    label: item.label,
    accent: item.accent || '#f3d08b',
    bottom: tier.bottom,
    jumpPeak: tier.jumpPeak,
    points: tier.points,
    jumped: false,
    x: 92,
    speed: OBSTACLE_SPEED * 1.15,
    hit: false,
  })
}

defineExpose({ launchSkill })

watch(
  () => props.skills,
  (nextSkills) => {
    if (nextSkills && nextSkills.length > 0) {
      nextIconIdx = 0
    }
  }
)

function stepRunner(ts) {
  if (!lastTs) lastTs = ts
  const dt = Math.min((ts - lastTs) / 1000, 0.06)
  lastTs = ts

  if (!document.hidden) {
    // 1. 更新小猫跳跃物理
    if (catY.value > 0 || catVy !== 0) {
      catY.value += catVy * dt
      catVy -= GRAVITY * dt
      if (catY.value <= 0) {
        catY.value = 0
        catVy = 0
        catTilt.value = 0
      } else {
        catTilt.value = Math.max(-10, Math.min(8, -catVy * 0.018))
      }
    }

    // 2. 定时生成新障碍
    spawnAccum += dt * 1000
    if (spawnAccum >= SPAWN_INTERVAL_MS && obstacles.value.length < 4) {
      spawnAccum = 0
      spawnObstacle(nextIconIdx++)
    }

    // 3. 推进障碍并在合适时机自动起跳撞击
    const nextList = []
    for (const ob of obstacles.value) {
      ob.x -= ob.speed * dt

      // 若是中高空障碍，在到达撞击点前恰好提前 tPeak 起跳，在最高点撞碎
      if (!ob.hit && !ob.jumped && ob.jumpPeak > 0 && ob.x > HIT_X_PERCENT) {
        const v0 = Math.sqrt(2 * GRAVITY * ob.jumpPeak)
        const tPeak = v0 / GRAVITY
        const eta = (ob.x - HIT_X_PERCENT) / ob.speed
        if (eta <= tPeak * 1.04 && catY.value <= 2) {
          ob.jumped = true
          jumpToPeak(ob.jumpPeak)
        }
      }

      if (!ob.hit && ob.x <= HIT_X_PERCENT) {
        ob.hit = true
        createBurst(HIT_X_PERCENT, ob.bottom, ob)
        triggerCatBump()
        addScore(ob.points || 10)
        emit('hit-skill', { label: ob.label, accent: ob.accent })

        const smashedId = ob.uid
        scheduleCleanup(() => {
          obstacles.value = obstacles.value.filter((item) => item.uid !== smashedId)
        }, 320)
      }

      if (ob.x > -12) {
        nextList.push(ob)
      }
    }
    obstacles.value = nextList
  }

  rafId = requestAnimationFrame(stepRunner)
}

onMounted(() => {
  tl = gsap.timeline({
    scrollTrigger: {
      trigger: cardRef.value,
      start: 'top 90%',
      toggleActions: 'play none none none'
    }
  })

  tl.fromTo(
    '.gsap-pop',
    { y: 18, opacity: 0 },
    { y: 0, opacity: 1, duration: 0.55, ease: 'power2.out', clearProps: 'transform' }
  )

  const reduceMotion = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  if (!reduceMotion) {
    const first = skillPool.value[nextIconIdx++]
    if (first) {
      const tier = pickHeightTier()
      obstacles.value.push({
        uid: uidSeq++,
        label: first.label,
        accent: first.accent || '#f3d08b',
        bottom: tier.bottom,
        jumpPeak: tier.jumpPeak,
        points: tier.points,
        jumped: false,
        x: 74,
        speed: OBSTACLE_SPEED,
        hit: false,
      })
    }
    rafId = requestAnimationFrame(stepRunner)
  }

  nextTick(() => {
    ScrollTrigger.refresh()
  })

  refreshTimer = setTimeout(() => {
    ScrollTrigger.refresh()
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
  if (rafId) cancelAnimationFrame(rafId)
  if (refreshTimer) clearTimeout(refreshTimer)
  if (bumpTimer) clearTimeout(bumpTimer)
  if (scorePopTimer) clearTimeout(scorePopTimer)
  cleanupTimers.forEach((t) => clearTimeout(t))
  cleanupTimers.clear()
  if (tl) {
    tl.scrollTrigger?.kill()
    tl.kill()
    tl = null
  }
})
</script>

<style scoped>
.showcase-card {
  width: 100%;
  max-width: 680px;
  margin: 0 auto;
  padding: 12px 0;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* 像素猫技能冲刺赛道（无框、无光晕） */
.cat-stage {
  position: relative;
  width: 100%;
  height: 268px;
  background: transparent;
  border: none;
  box-shadow: none;
  overflow: hidden;
  cursor: pointer;
  user-select: none;
}

/* 马里奥风格无框 8-bit 像素 HUD（顶部居中） */
.mario-hud {
  position: absolute;
  top: 2px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 9;
  display: inline-flex;
  align-items: center;
  gap: 28px;
  background: transparent;
  border: none;
  box-shadow: none;
  pointer-events: none;
  image-rendering: pixelated;
}

.pixel-score-group,
.pixel-coin-group {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  transition: transform 0.12s steps(2, end);
}

.pixel-coin-group {
  gap: 5px;
}

.pixel-glyph {
  width: 22px;
  height: 22px;
  display: block;
  overflow: visible;
}

.pixel-glyph--mul {
  width: 17px;
  height: 17px;
  margin: 0 1px;
}

.glyph-fill {
  fill: #ffffff;
  transition: fill 0.12s steps(2, end);
}

.pixel-score-group.is-pop,
.pixel-coin-group.is-pop {
  transform: translateY(-2px);
}

.pixel-score-group.is-pop .glyph-fill,
.pixel-coin-group.is-pop .glyph-fill {
  fill: #f7c844;
}

.pixel-coin {
  width: 22px;
  height: 26px;
  display: block;
  margin-right: 2px;
  animation: mario-coin-shimmer 0.85s steps(3, end) infinite;
}

@keyframes mario-coin-shimmer {
  0%, 100% { filter: brightness(1); }
  50% { filter: brightness(1.18); }
}

.cat-ground-line {
  position: absolute;
  left: 2%;
  right: 2%;
  bottom: 34px;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(243, 208, 139, 0.34) 12%, rgba(243, 208, 139, 0.34) 88%, transparent);
  pointer-events: none;
}

.track-dashes {
  position: absolute;
  left: 2%;
  right: 2%;
  bottom: 24px;
  height: 2px;
  opacity: 0.28;
  background-image: repeating-linear-gradient(
    90deg,
    rgba(243, 208, 139, 0.75) 0 8px,
    transparent 8px 34px
  );
  background-size: 34px 2px;
  animation: track-scroll 0.65s linear infinite;
  mask-image: linear-gradient(90deg, transparent, #000 10%, #000 90%, transparent);
  -webkit-mask-image: linear-gradient(90deg, transparent, #000 10%, #000 90%, transparent);
  pointer-events: none;
}

@keyframes track-scroll {
  from { background-position-x: 0; }
  to { background-position-x: -34px; }
}

/* 赛道上的奔跑猫容器 */
.cat-actor {
  position: absolute;
  bottom: 31px;
  z-index: 6;
  pointer-events: none;
  will-change: transform;
}

.cat-actor.is-airborne .paw-dust {
  opacity: 0;
  transition: opacity 0.1s ease;
}

.about-cat-runner.is-bumping {
  animation: cat-bump 240ms cubic-bezier(0.22, 1, 0.36, 1);
}

@keyframes cat-bump {
  0%   { transform: translateX(0) scale(1); }
  35%  { transform: translateX(5px) scale(1.07, 0.94); }
  100% { transform: translateX(0) scale(1); }
}

.about-cat-runner {
  position: relative;
  width: 144px;
  height: 91px;
  pointer-events: none;
  --cat-stride: 520ms;
}

.about-cat-runner::before,
.about-cat-runner::after {
  content: '';
  position: absolute;
  left: 12px;
  top: 45%;
  width: 9px;
  height: 3px;
  background: #f2c58d;
  box-shadow: -6px 2px 0 -0.5px #e8aa71;
  transform-origin: right center;
  opacity: 0;
  animation: about-cat-trail var(--cat-stride) linear infinite;
}

.about-cat-runner::after {
  left: 19px;
  top: 40%;
  width: 6px;
  height: 2px;
  background: #ffe3a8;
  box-shadow: -7px -3px 0 #e9b981;
  animation-delay: calc(var(--cat-stride) * -0.5);
}

.about-cat-runner .paw-dust::before,
.about-cat-runner .paw-dust::after {
  content: '';
  position: absolute;
  left: 42px;
  bottom: 2px;
  width: 3px;
  height: 3px;
  background: #e9c99c;
  opacity: 0;
  animation: about-paw-scuff var(--cat-stride) linear infinite;
}

.about-cat-runner .paw-dust::after {
  left: 114px;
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
    transform: translate(-12px, -5px);
    box-shadow: -5px 2px #bba384, 4px -2px #efd8b5;
  }
  50%, 100% {
    transform: translate(-22px, -2px);
    box-shadow: -8px 1px #bba384, 7px -3px #efd8b5;
  }
}

@keyframes about-cat-trail {
  0%   { opacity: 0; transform: translate(0, 0) scaleX(0.6); }
  20%  { opacity: 0.75; transform: translate(-6px, 1px) scaleX(1); }
  65%  { opacity: 0.42; transform: translate(-22px, -2px) scaleX(0.75); }
  100% { opacity: 0; transform: translate(-34px, -5px) scaleX(0.25); }
}

@keyframes about-cat-stride {
  from { background-position-x: 0; }
  to { background-position-x: calc(100% * 8 / 7); }
}

/* 赛道技能标签障碍物（无图标，与右侧胶囊标签呼应） */
.skill-obstacle {
  position: absolute;
  bottom: 44px;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 5;
  pointer-events: none;
  will-change: left, transform, opacity;
}

.ob-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 14px;
  border-radius: 8px;
  background: rgba(24, 26, 33, 0.92);
  border: 1px solid color-mix(in srgb, var(--accent) 52%, rgba(255, 255, 255, 0.14));
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.42), 0 0 12px color-mix(in srgb, var(--accent) 18%, transparent);
  white-space: nowrap;
}

.ob-dot {
  width: 6px;
  height: 6px;
  border-radius: 1px;
  background: var(--accent);
  box-shadow: 0 0 8px var(--accent);
  flex-shrink: 0;
}

.ob-text {
  font-family: 'YouSheBiaoTiHei', '优设标题黑', ui-monospace, SFMono-Regular, sans-serif;
  font-size: 13px;
  letter-spacing: 0.04em;
  color: #f3efe7;
  line-height: 1;
}

.skill-obstacle.is-smashed {
  animation: obstacle-smash 320ms cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes obstacle-smash {
  0% {
    opacity: 1;
    transform: translateX(-50%) scale(1) rotate(0deg);
    filter: brightness(2);
  }
  45% {
    opacity: 0.9;
    transform: translateX(-18%) translateY(-28px) scale(1.22) rotate(18deg);
    filter: brightness(1.6);
  }
  100% {
    opacity: 0;
    transform: translateX(18%) translateY(-48px) scale(0.55) rotate(36deg);
    filter: brightness(1);
  }
}

/* 撞击特效层 */
.fx-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 8;
}

.impact-burst {
  position: absolute;
  transform: translateX(-50%);
}

.impact-ring {
  position: absolute;
  left: 0;
  top: 0;
  width: 16px;
  height: 16px;
  margin-left: -8px;
  margin-top: -8px;
  border-radius: 50%;
  border: 2px solid var(--accent);
  box-shadow: 0 0 12px var(--accent);
  animation: ring-expand 480ms cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes ring-expand {
  0% { transform: scale(0.4); opacity: 0.95; }
  100% { transform: scale(4.2); opacity: 0; }
}

.impact-pop {
  position: absolute;
  left: 0;
  top: -18px;
  transform: translateX(-50%);
  white-space: nowrap;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 12px;
  font-weight: 700;
  color: var(--accent);
  text-shadow: 0 0 10px color-mix(in srgb, var(--accent) 55%, transparent), 0 2px 6px rgba(0, 0, 0, 0.85);
  animation: pop-float 720ms cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes pop-float {
  0% { opacity: 0; transform: translate(-50%, 6px) scale(0.8); }
  22% { opacity: 1; transform: translate(-50%, -10px) scale(1.08); }
  100% { opacity: 0; transform: translate(-50%, -38px) scale(0.96); }
}

.pixel-shard {
  position: absolute;
  left: 0;
  top: 0;
  width: var(--size);
  height: var(--size);
  background: var(--color);
  box-shadow: 0 0 6px var(--color);
  opacity: 0;
  animation: shard-fly 620ms cubic-bezier(0.16, 1, 0.3, 1) var(--delay) forwards;
}

@keyframes shard-fly {
  0% {
    opacity: 1;
    transform: translate(0, 0) scale(1);
  }
  70% {
    opacity: 0.9;
  }
  100% {
    opacity: 0;
    transform: translate(var(--dx), var(--dy)) scale(0.35);
  }
}

@media (prefers-reduced-motion: reduce) {
  .track-dashes,
  .about-cat-runner::before,
  .about-cat-runner::after,
  .about-cat-runner .paw-dust::before,
  .about-cat-runner .paw-dust::after {
    animation: none;
  }
  .about-cat-runner .running-cat {
    animation: none;
    background-position-x: 100%;
  }
}

@media (max-width: 900px) {
  .cat-stage {
    height: 220px;
  }

  .about-cat-runner {
    transform: scale(0.76);
    transform-origin: center bottom;
  }

  .ob-pill {
    padding: 6px 11px;
    gap: 6px;
  }

  .ob-text {
    font-size: 11.5px;
  }
}
</style>
