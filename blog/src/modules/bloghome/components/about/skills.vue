<!-- src/modules/bloghome/components/about/skills.vue -->
<template>
  <div
    class="skill-group animate__animated animate__fadeIn"
    :style="{ animationDelay: `${index * 0.2}s` }"
  >
    <div class="skill-group-title">{{ group.title }}</div>
    <div class="skill-tags">
      <span
        class="skill-tag animate__animated animate__fadeIn"
        :class="{ 'is-hit': activeSkill === item }"
        v-for="(item, i) in group.items"
        :key="item"
        :style="{
          animationDelay: `${index * 0.2 + (i + 1) * 0.08}s`,
          '--hit-accent': activeAccent,
        }"
        @click="$emit('select-skill', item)"
        title="点击发射到左侧赛道"
      >
        {{ item }}
      </span>
    </div>
  </div>
</template>

<script setup>
import 'animate.css'
defineProps({
  group: { type: Object, required: true },
  index: { type: Number, default: 0 },
  activeSkill: { type: String, default: '' },
  activeAccent: { type: String, default: '#f3d08b' },
})
defineEmits(['select-skill'])
</script>

<style scoped>
.skill-group {
  padding: 14px 0;
  border-radius: 8px;
  transition: 0.25s;
}

.skill-group-title {
  display: flex;
  align-items: center;
  margin-bottom: 14px;
  font-size: 17px;
  font-family: 'YouSheBiaoTiHei', '优设标题黑', sans-serif;
  font-weight: normal;
  letter-spacing: 2px;
  color: #D1D5DB;
}

.skill-group-title::after {
  content: "";
  flex: 1;
  height: 1px;
  margin-left: 14px;
  background: linear-gradient(to right, rgba(255, 255, 255, 0.15), transparent);
}

.skill-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

/* 太空暗岩玻璃胶囊标签 */
.skill-tag {
  display: flex;
  position: relative;
  align-items: center;
  justify-content: center;
  padding: 6px 14px;
  font-size: 13px;
  font-family: 'YouSheBiaoTiHei', '优设标题黑', sans-serif;
  font-weight: normal;
  color: #E2E4E9;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 6px;
  cursor: default;
  backdrop-filter: blur(8px);
  transition: all 0.25s ease;
}

.skill-tag:hover {
  background: rgba(255, 255, 255, 0.18);
  color: #FFFFFF;
  border-color: rgba(255, 255, 255, 0.35);
  transform: translateY(-2px) scale(1.06);
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.4), 0 0 10px rgba(255, 255, 255, 0.2);
}

.skill-tag.is-hit {
  background: color-mix(in srgb, var(--hit-accent) 22%, rgba(255, 255, 255, 0.08));
  color: #ffffff;
  border-color: var(--hit-accent);
  transform: translateY(-2px) scale(1.07);
  box-shadow:
    0 6px 18px rgba(0, 0, 0, 0.45),
    0 0 16px color-mix(in srgb, var(--hit-accent) 42%, transparent);
}
</style>