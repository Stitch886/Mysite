<template>
  <div class="character-container">
    <picture v-for="layer in ['body', 'reflection']" :key="layer" :class="'character-' + layer">
      <source media="(prefers-reduced-motion: reduce)" :srcset="seatedCat" />
      <source type="image/avif" :srcset="animatedCat" />
      <img
        :src="fallbackCat"
        width="276"
        height="224"
        :alt="layer === 'body' ? '石台上的三花猫抬头望星、舔爪、趴下，又伸了个懒腰' : ''"
      />
    </picture>
  </div>
</template>

<script setup>
import seatedCat from '@/assets/natsume/pedestal-calico.webp'
import animatedCat from '@/assets/natsume/pedestal-cat-motions.avif'
import fallbackCat from '@/assets/natsume/pedestal-cat-motions.webp'
</script>

<style scoped>
.character-container {
  position: absolute;
  transform: translateY(268px);
  z-index: 100;
  display: flex;
  flex-direction: column;
  align-items: center;
  pointer-events: none;
}

.character-container::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 80px;
  height: 7px;
  transform: translate(-48%, -65%);
  background: radial-gradient(ellipse, rgb(25 26 35 / 48%), transparent 72%);
}

.character-body,
.character-reflection {
  display: block;
  width: 168px;
}

.character-container img {
  display: block;
  width: 100%;
  height: auto;
}

.character-body {
  position: relative;
  user-select: none;
}

.character-reflection {
  transform: scaleY(-1) translateY(3px);
  opacity: 0.13;
  mask-image: linear-gradient(to top, black, transparent 16%);
  filter: blur(1.6px);
}
</style>
