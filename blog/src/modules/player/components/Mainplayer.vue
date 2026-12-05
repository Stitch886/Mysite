<template>
  <div class="main">
    <div class="content">
      <div class="left-col">
        <div class="disc-box">
          <img
            class="disc"
            :class="{ spin: !audioStore.paused }"
            :src="audioStore.currentCoverUrl || defaultCover"
            alt="cover"
          />
          <div class="disc-ring"></div>
        </div>
      </div>

      <div class="right-col">
        <LyricView />
      </div>
    </div>

    <div class="bottom-bar">
      <div class="bb-now">
        <div class="bb-name">{{ audioStore.currentSong?.name || '夏夜风铃' }}</div>
        <div class="bb-artist">{{ audioStore.currentSong?.artist || '静待一曲' }}</div>
      </div>

      <div class="bb-center">
        <div class="ctrls">
          <button class="cbtn" :class="{ on: audioStore.isShuffle }" @click="audioStore.toggleMode('shuffle')">⇄</button>
          <button class="cbtn" @click="audioStore.prev()">◄◄</button>
          <button class="cbtn" @click="audioStore.togglePlay()">
            <div class="container">
              <svg
                v-if="audioStore.paused"
                class="play"
                xmlns="http://www.w3.org/2000/svg"
                height="1em"
                viewBox="0 0 384 512"
              >
                <path
                  d="M73 39c-14.8-9.1-33.4-9.4-48.5-.9S0 62.6 0 80V432c0 17.4 9.4 33.4 24.5 41.9s33.7 8.1 48.5-.9L361 297c14.3-8.7 23-24.2 23-41s-8.7-32.2-23-41L73 39z"
                />
              </svg>
              <svg
                v-else
                class="pause"
                xmlns="http://www.w3.org/2000/svg"
                height="1em"
                viewBox="0 0 320 512"
              >
                <path
                  d="M48 64C21.5 64 0 85.5 0 112V400c0 26.5 21.5 48 48 48H80c26.5 0 48-21.5 48-48V112c0-26.5-21.5-48-48-48H48zm192 0c-26.5 0-48 21.5-48 48V400c0 26.5 21.5 48 48 48h32c26.5 0 48-21.5 48-48V112c0-26.5-21.5-48-48-48H240z"
                />
              </svg>
            </div>
          </button>
          <button class="cbtn" @click="audioStore.next()">►►</button>
          <button class="cbtn" :class="{ on: audioStore.isLoop }" @click="audioStore.toggleMode('loop')">↻</button>
        </div>

        <div class="prog">
          <span class="tm">{{ fmt(audioStore.currentTime) }}</span>
          <div
            class="bar-wrap"
            :class="{ dragging }"
            @pointerdown="onSeekStart"
          >
            <div class="bar-fill" :style="{ width: displayPercent + '%' }"></div>
          </div>
          <span class="tm">{{ fmt(audioStore.duration) }}</span>
        </div>
      </div>

      <div class="bb-right">
        <div class="vol">
          <span>◖</span>
          <div class="vbar" @click="onSetVolume">
            <div class="vfill" :style="{ width: audioStore.volume * 100 + '%' }"></div>
          </div>
          <span>◗</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useAudioStore } from '@/stores/audioStore'
import defaultCoverImg from '@/assets/natsume/player-cover.svg'
import LyricView from './LyricView.vue'

const audioStore = useAudioStore()
const defaultCover = defaultCoverImg

function fmt(t: number): string {
  if (!t || isNaN(t)) return '0:00'
  const m = Math.floor(t / 60)
  const s = Math.floor(t % 60)
  return `${m}:${s < 10 ? '0' : ''}${s}`
}

// ── 进度条拖动：拖动中只预览，松手才真正 seek，避免音频频繁跳变 ──
const dragging = ref(false)
const dragPercent = ref(0)

const displayPercent = computed(() =>
  dragging.value ? dragPercent.value : audioStore.progressPercent
)

function pctFromEvent(e: PointerEvent, el: HTMLElement): number {
  const rect = el.getBoundingClientRect()
  return Math.min(1, Math.max(0, (e.clientX - rect.left) / rect.width))
}

function onSeekStart(e: PointerEvent) {
  const wrap = e.currentTarget as HTMLElement
  dragPercent.value = pctFromEvent(e, wrap) * 100
  dragging.value = true
  wrap.setPointerCapture(e.pointerId)

  const onMove = (ev: PointerEvent) => {
    dragPercent.value = pctFromEvent(ev, wrap) * 100
  }
  const onUp = () => {
    dragging.value = false
    audioStore.seek(dragPercent.value / 100)
    wrap.removeEventListener('pointermove', onMove)
    wrap.removeEventListener('pointerup', onUp)
    wrap.removeEventListener('pointercancel', onUp)
  }
  wrap.addEventListener('pointermove', onMove)
  wrap.addEventListener('pointerup', onUp)
  wrap.addEventListener('pointercancel', onUp)
}

function onSetVolume(e: MouseEvent) {
  const rect = (e.currentTarget as HTMLElement).getBoundingClientRect()
  let vol = (e.clientX - rect.left) / rect.width
  vol = Math.min(1, Math.max(0, vol))
  audioStore.setVolume(vol)
}
</script>

<style scoped>
.main {
  display: flex;
  flex: 1;
  flex-direction: column;
  padding: 0;
  position: relative;
  background-color: #07070a;
  background-image:
    linear-gradient(to bottom, rgba(7, 7, 10, 0.55), rgba(7, 7, 10, 0.85));
  background-position: center center;
  background-repeat: no-repeat;
  background-size: cover;
  box-shadow: inset 0 0 150px rgba(7, 7, 10, 0.9);
}

.content {
  flex: 1;
  min-height: 0;
  display: flex;
  flex-direction: row;
  align-items: stretch;
  justify-content: center;
  gap: 56px;
  padding: 30px 56px;
}

.left-col {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.right-col {
  flex: 1;
  min-width: 0;
  max-width: 520px;
  display: flex;
}

.bottom-bar {
  height: 84px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  gap: 24px;
  padding: 0 28px;
  background: rgba(14, 15, 21, 0.92);
  border-top: 1px solid rgba(243, 208, 139, 0.14);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  box-shadow: 0 -10px 40px rgba(0, 0, 0, 0.42);
}

.bb-now {
  width: 210px;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.bb-name {
  font-size: .85rem;
  font-weight: 500;
  color: #f3efe7;
  letter-spacing: 0.4px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.bb-artist {
  font-size: .72rem;
  color: rgba(226, 224, 218, 0.56);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.bb-center {
  flex: 1;
  max-width: 620px;
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
}

.bb-right {
  width: 210px;
  min-width: 0;
  display: flex;
  justify-content: flex-end;
}

.disc-box {
  position: relative;
  width: 300px;
  height: 300px;
}

.disc {
  height: 100%;
  width: 100%;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid rgba(243, 208, 139, 0.28);
  box-shadow: 0 0 42px rgba(212, 163, 115, 0.16), inset 0 0 40px rgba(0, 0, 0, 0.6);
  animation: spin 24s linear infinite;
  animation-play-state: paused;
}

.disc.spin {
  animation-play-state: running;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.disc-ring {
  position: absolute;
  top: -8px;
  left: -8px;
  right: -8px;
  bottom: -8px;
  border-radius: 50%;
  border: 1px solid rgba(243, 208, 139, 0.12);
  box-shadow: 0 0 60px rgba(212, 163, 115, 0.08);
  pointer-events: none;
}

.prog {
  width: 100%;
  display: flex;
  align-items: center;
  gap: 12px;
}

.prog .tm {
  font-size: .72rem;
  min-width: 36px;
  text-align: center;
  color: rgba(226, 224, 218, 0.72);
  font-variant-numeric: tabular-nums;
}

.bar-wrap {
  flex: 1;
  background: rgba(255, 255, 255, 0.12);
  height: 5px;
  border-radius: 999px;
  position: relative;
  cursor: pointer;
  touch-action: none; /* 拖动时禁止触摸滚动，保证手指能平滑拖进度条 */
}
.bar-wrap.dragging {
  cursor: grabbing;
}

.bar-fill {
  height: 100%;
  width: 0%;
  border-radius: 999px;
  position: relative;
  background: linear-gradient(90deg, #c9925c, #f3d08b);
  box-shadow: 0 0 10px rgba(243, 208, 139, 0.28);
}

.bar-fill::after {
  content: '';
  position: absolute;
  right: -6px;
  top: -3.5px;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: #fbf3df;
  box-shadow: 0 0 8px rgba(243, 208, 139, 0.75);
  opacity: 0;
  transition: opacity 0.18s ease, transform 0.18s ease;
}

.bar-wrap:hover .bar-fill::after,
.bar-wrap.dragging .bar-fill::after {
  opacity: 1;
}

.ctrls {
  display: flex;
  align-items: center;
  gap: 16px;
}

.cbtn {
  background: none;
  border: none;
  color: rgba(226, 224, 218, 0.62);
  cursor: pointer;
  font-size: 1.05rem;
  width: 36px;
  height: 36px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  transition: color 0.18s ease, background-color 0.18s ease, transform 0.18s ease;
  font-family: inherit;
}

.cbtn:hover {
  color: #faf7f2;
  background: rgba(255, 255, 255, 0.08);
}

.cbtn.on {
  color: #f3d08b;
  text-shadow: 0 0 8px rgba(243, 208, 139, 0.4);
}

/* 底部播放条内：按钮更紧凑均衡 */
.bottom-bar .cbtn {
  width: 36px;
  height: 36px;
  font-size: 1rem;
  border-radius: 999px;
}

.bottom-bar .container {
  --size: 38px;
}

.container {
  --color: #14151c;
  --size: 38px;
  width: var(--size);
  height: var(--size);
  border-radius: 50%;
  background: #f5f0e6;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.35);
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
  cursor: pointer;
  user-select: none;
  transition: transform 0.18s ease, background-color 0.18s ease;
}

.container:hover {
  background: #ffffff;
  transform: scale(1.06);
}

.container .play,
.container .pause {
  position: absolute;
  width: 14px;
  height: 14px;
  fill: var(--color);
  animation: keyframes-fill 0.25s;
}

.container .play {
  margin-left: 2px;
}

@keyframes keyframes-fill {
  0% {
    transform: scale(0);
    opacity: 0;
  }
  50% {
    transform: scale(1.1);
  }
}

.vol {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  max-width: 156px;
}

.vol span {
  font-size: .75rem;
  color: rgba(226, 224, 218, 0.56);
}

.vbar {
  flex: 1;
  height: 4px;
  background: rgba(255, 255, 255, 0.12);
  cursor: pointer;
  border-radius: 999px;
}

.vfill {
  height: 100%;
  width: 70%;
  background: linear-gradient(90deg, #c9925c, #f3d08b);
  border-radius: 999px;
}
</style>