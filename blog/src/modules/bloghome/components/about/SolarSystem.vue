<template>
  <canvas ref="canvas" class="solar-system" role="img"
    aria-label="太阳和八大行星的动态示意图，月球绕地球运行。天体大小、距离和周期经过压缩。"
    aria-description="天体贴图来自 Solar System Scope，以 CC BY 4.0 授权。">
    <a href="/credits/solar-textures.txt">天体贴图来源和授权</a>
  </canvas>
</template>

<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import atlasUrl from '@/assets/natsume/solar/bodies.webp'

const canvas = ref(null)
const turn = Math.PI * 2
// atlas index, orbit radius, apparent radius, seconds per orbit, starting angle.
const orbits = [
  [1, 83, 8, 22, 166],    // 水星
  [2, 124, 15, 31, 320],  // 金星
  [3, 170, 21, 42, 200],  // 地球
  [4, 214, 13, 52, 73],   // 火星
  [5, 273, 41, 68, 17],   // 木星
  [6, 344, 32, 85, 152],  // 土星
  [7, 414, 21, 99, 300],  // 天王星
  [8, 486, 20, 116, 227], // 海王星
]

let dispose
onUnmounted(() => dispose?.())
onMounted(() => {
  const el = canvas.value
  const ctx = el.getContext('2d')
  if (!ctx) return
  const image = new Image()
  const motion = matchMedia('(prefers-reduced-motion: reduce)')
  let width = 0, height = 0, visible = true, ready = false
  let frame = 0, previous = null, elapsed = 0

  function tile(index, x, y, w, h) {
    const size = image.naturalWidth / 4
    ctx.drawImage(image, index % 4 * size, Math.floor(index / 4) * size, size, size, x, y, w, h)
  }

  function drawBody(body) {
    const { index, x, y, r } = body
    ctx.save()
    ctx.translate(x, y)
    const ring = half => {
      ctx.save()
      ctx.rotate(-.32)
      ctx.beginPath()
      ctx.rect(-2.2*r, half === 'back' ? -r : 0, 4.4*r, r)
      ctx.clip()
      tile(10, -2.1*r, -.65*r, 4.2*r, 1.3*r)
      ctx.restore()
    }
    if (index === 6) ring('back')
    if (!index) {
      const glow = ctx.createRadialGradient(0,0,r*.85,0,0,r*2.2)
      glow.addColorStop(0,'rgba(255,180,101,.48)')
      glow.addColorStop(.38,'rgba(250,160,81,.12)')
      glow.addColorStop(1,'rgba(232,140,64,0)')
      ctx.fillStyle=glow
      ctx.fillRect(-2.2*r,-2.2*r,4.4*r,4.4*r)
    }
    ctx.save()
    if (index === 5 || index === 6) ctx.rotate(index === 6 ? -.32 : -.09)
    tile(index, -r, -r, 2*r, 2*r)
    ctx.restore()
    if (index) {
      // Keep the bright side facing the Sun as the body crosses the sky.
      const direction = Math.atan2(-y,-x), lx = Math.cos(direction)*r, ly = Math.sin(direction)*r
      const shade = ctx.createLinearGradient(lx,ly,-lx,-ly)
      shade.addColorStop(0,'rgba(13,16,23,0)')
      shade.addColorStop(.38,'rgba(13,16,23,.04)')
      shade.addColorStop(.73,'rgba(13,16,23,.49)')
      shade.addColorStop(1,'rgba(13,16,23,.87)')
      ctx.beginPath()
      ctx.arc(0,0,r,0,turn)
      ctx.fillStyle=shade
      ctx.fill()
    }
    if (index === 6) ring('front')
    ctx.restore()
  }

  function draw() {
    if (!ready || !width || !height) return
    const mobile = width <= 650
    const tilt = mobile ? -.74 : -.16
    const depth = mobile ? .46 : .43
    const scale = Math.min(width / (mobile ? 837 : 1090), height / (mobile ? 760 : 525), 1.42)
    const sizeFactor = mobile ? 1.13 : 1
    ctx.clearRect(0,0,width,height)
    ctx.save()
    ctx.translate(width / 2,height *.51)
    ctx.scale(scale,scale)
    const bodies = [{index:0,x:0,y:0,z:0,r:45*sizeFactor}]
    for (const [index,radius,size,period,phase] of orbits) {
      const angle = elapsed / period * turn + phase * Math.PI / 180
      const u = radius * Math.cos(angle), z = radius * Math.sin(angle), v = z * depth
      const x = u * Math.cos(tilt) - v * Math.sin(tilt)
      const y = u * Math.sin(tilt) + v * Math.cos(tilt)
      const r = size * sizeFactor * (1 + z / 2300)
      bodies.push({index,x,y,z,r})
      if (index === 3) {
        const a = elapsed / 7.5 * turn - .65, orbit = r * 1.85
        const dx = orbit * Math.cos(a), dy = orbit * .54 * Math.sin(a)
        bodies.push({index:9,x:x+dx*.94+dy*.34,y:y-dx*.34+dy*.94,z:z+orbit*Math.sin(a),r:r*.28})
      }
    }
    bodies.sort((a,b)=>a.z-b.z).forEach(drawBody)
    ctx.restore()
  }

  function animate(now) {
    if (previous !== null) elapsed += Math.min((now-previous)/1000,.1)
    previous = now
    draw()
    frame = requestAnimationFrame(animate)
  }
  function update() {
    cancelAnimationFrame(frame)
    previous = null
    draw()
    if (ready && visible && !document.hidden && !motion.matches) frame=requestAnimationFrame(animate)
  }
  function resize() {
    width=el.clientWidth
    height=el.clientHeight
    const dpr=Math.min(devicePixelRatio || 1,2)
    el.width=Math.round(width*dpr)
    el.height=Math.round(height*dpr)
    ctx.setTransform(dpr,0,0,dpr,0,0)
    draw()
  }
  const sizing = new ResizeObserver(resize)
  const visibility = new IntersectionObserver(([entry])=>{visible=entry.isIntersecting; update()})
  sizing.observe(el)
  visibility.observe(el)
  motion.addEventListener('change',update)
  document.addEventListener('visibilitychange',update)
  image.onload=()=>{ready=true; resize(); update()}
  image.src=atlasUrl
  dispose=()=>{
    cancelAnimationFrame(frame)
    sizing.disconnect()
    visibility.disconnect()
    motion.removeEventListener('change',update)
    document.removeEventListener('visibilitychange',update)
    image.onload=null
  }
})
</script>

<style scoped>
.solar-system {
  position: absolute;
  z-index: 2;
  top: clamp(56px, 8vh, 88px);
  width: 100%;
  height: 54%;
  pointer-events: none;
}
@media (max-width: 650px) {
  .solar-system { top: 60px; height: 48%; }
}
</style>
