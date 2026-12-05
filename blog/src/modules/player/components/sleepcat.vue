<template>
  <div class="pixel-cat-box" aria-hidden="true">
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 64 42"
      class="pixel-cat-svg"
      shape-rendering="crispEdges"
    >
      <!-- 暗砖窗台像素边缘（低对比，融入侧栏） -->
      <rect x="4" y="29" width="56" height="1" fill="#f3d08b" fill-opacity="0.28" />
      <rect x="6" y="30" width="52" height="1" fill="#232530" />
      <rect x="10" y="34" width="44" height="1" fill="#1e202b" />
      <rect x="16" y="30" width="1" height="4" fill="#1e202b" />
      <rect x="28" y="30" width="1" height="4" fill="#1e202b" />
      <rect x="40" y="30" width="1" height="4" fill="#1e202b" />
      <rect x="48" y="30" width="1" height="4" fill="#1e202b" />
      <rect x="22" y="34" width="1" height="4" fill="#1a1c26" />
      <rect x="34" y="34" width="1" height="4" fill="#1a1c26" />
      <rect x="44" y="34" width="1" height="4" fill="#1a1c26" />

      <!-- 像素三花猫背影主体（圆润梨形端坐背影） -->
      <g class="pixel-cat-body">
        <!-- 深咖像素外轮廓（斜角圆润处理） -->
        <!-- 左耳 -->
        <rect x="25" y="6" width="2" height="1" fill="#26201e" />
        <rect x="24" y="7" width="1" height="3" fill="#26201e" />
        <rect x="27" y="7" width="1" height="1" fill="#26201e" />
        <rect x="28" y="8" width="1" height="1" fill="#26201e" />
        <!-- 右耳 -->
        <rect x="37" y="6" width="2" height="1" fill="#26201e" />
        <rect x="39" y="7" width="1" height="3" fill="#26201e" />
        <rect x="36" y="7" width="1" height="1" fill="#26201e" />
        <rect x="35" y="8" width="1" height="1" fill="#26201e" />
        <!-- 头顶与圆脸颊 -->
        <rect x="29" y="9" width="6" height="1" fill="#26201e" />
        <rect x="23" y="10" width="1" height="5" fill="#26201e" />
        <rect x="40" y="10" width="1" height="5" fill="#26201e" />
        <rect x="24" y="15" width="1" height="2" fill="#26201e" />
        <rect x="39" y="15" width="1" height="2" fill="#26201e" />
        <!-- 颈部收腰 -->
        <rect x="25" y="17" width="1" height="1" fill="#26201e" />
        <rect x="38" y="17" width="1" height="1" fill="#26201e" />
        <!-- 圆润梨形肩膀与臀部 -->
        <rect x="23" y="18" width="2" height="1" fill="#26201e" />
        <rect x="39" y="18" width="2" height="1" fill="#26201e" />
        <rect x="22" y="19" width="1" height="3" fill="#26201e" />
        <rect x="41" y="19" width="1" height="3" fill="#26201e" />
        <rect x="21" y="22" width="1" height="5" fill="#26201e" />
        <rect x="42" y="22" width="1" height="5" fill="#26201e" />
        <rect x="22" y="27" width="1" height="1" fill="#26201e" />
        <rect x="41" y="27" width="1" height="1" fill="#26201e" />
        <rect x="23" y="28" width="18" height="1" fill="#26201e" />

        <!-- 双耳填充（左橘、右青灰） -->
        <rect x="25" y="7" width="2" height="3" fill="#df8f4d" />
        <rect x="27" y="8" width="1" height="2" fill="#df8f4d" />
        <rect x="37" y="7" width="2" height="3" fill="#59606e" />
        <rect x="36" y="8" width="1" height="2" fill="#59606e" />

        <!-- 后脑勺奶白填充 -->
        <rect x="24" y="10" width="16" height="5" fill="#f8f3ea" />
        <rect x="25" y="15" width="14" height="2" fill="#f5efe4" />
        <!-- 后脑勺三花色块 -->
        <rect x="24" y="10" width="5" height="4" fill="#df8f4d" />
        <rect x="25" y="14" width="3" height="1" fill="#c7783b" />
        <rect x="35" y="10" width="5" height="4" fill="#59606e" />
        <rect x="36" y="14" width="3" height="1" fill="#494f5c" />

        <!-- 颈部红项圈（背面一抹红绳） -->
        <rect x="26" y="17" width="12" height="1" fill="#c83f35" />

        <!-- 圆润身躯填充 -->
        <rect x="25" y="18" width="14" height="1" fill="#f8f3ea" />
        <rect x="23" y="19" width="18" height="3" fill="#f8f3ea" />
        <rect x="22" y="22" width="20" height="5" fill="#f3ece0" />
        <rect x="23" y="27" width="18" height="1" fill="#d9d0c2" />

        <!-- 背部三花花纹（自然不对称） -->
        <rect x="23" y="19" width="6" height="4" fill="#df8f4d" />
        <rect x="22" y="23" width="5" height="3" fill="#c97b3e" />
        <rect x="34" y="19" width="7" height="4" fill="#59606e" />
        <rect x="35" y="23" width="7" height="4" fill="#4c525f" />
        <!-- 脊背柔和月光高光 -->
        <rect x="30" y="19" width="3" height="7" fill="#ffffff" fill-opacity="0.45" />
      </g>

      <!-- 4 帧像素尾巴：垂在砖墙前轻柔左右摇摆 -->
      <!-- 帧 1：向左摆 -->
      <g class="tail-frame tail-f1">
        <rect x="31" y="28" width="3" height="1" fill="#26201e" />
        <rect x="30" y="29" width="3" height="2" fill="#ece4d6" />
        <rect x="29" y="29" width="1" height="3" fill="#26201e" />
        <rect x="33" y="29" width="1" height="2" fill="#26201e" />
        <rect x="28" y="31" width="3" height="3" fill="#ece4d6" />
        <rect x="27" y="31" width="1" height="4" fill="#26201e" />
        <rect x="31" y="31" width="1" height="3" fill="#26201e" />
        <rect x="26" y="34" width="3" height="3" fill="#df8f4d" />
        <rect x="25" y="34" width="1" height="4" fill="#26201e" />
        <rect x="29" y="34" width="1" height="3" fill="#26201e" />
        <rect x="25" y="37" width="3" height="2" fill="#59606e" />
        <rect x="24" y="37" width="1" height="2" fill="#26201e" />
        <rect x="28" y="37" width="1" height="2" fill="#26201e" />
        <rect x="25" y="39" width="3" height="1" fill="#26201e" />
      </g>

      <!-- 帧 2：居中微左 -->
      <g class="tail-frame tail-f2">
        <rect x="31" y="28" width="3" height="1" fill="#26201e" />
        <rect x="31" y="29" width="3" height="3" fill="#ece4d6" />
        <rect x="30" y="29" width="1" height="4" fill="#26201e" />
        <rect x="34" y="29" width="1" height="4" fill="#26201e" />
        <rect x="30" y="32" width="3" height="3" fill="#ece4d6" />
        <rect x="29" y="32" width="1" height="4" fill="#26201e" />
        <rect x="33" y="32" width="1" height="4" fill="#26201e" />
        <rect x="30" y="35" width="3" height="2" fill="#df8f4d" />
        <rect x="30" y="37" width="3" height="2" fill="#59606e" />
        <rect x="29" y="36" width="1" height="3" fill="#26201e" />
        <rect x="33" y="36" width="1" height="3" fill="#26201e" />
        <rect x="30" y="39" width="3" height="1" fill="#26201e" />
      </g>

      <!-- 帧 3：向右摆 -->
      <g class="tail-frame tail-f3">
        <rect x="31" y="28" width="3" height="1" fill="#26201e" />
        <rect x="32" y="29" width="3" height="2" fill="#ece4d6" />
        <rect x="31" y="29" width="1" height="2" fill="#26201e" />
        <rect x="35" y="29" width="1" height="3" fill="#26201e" />
        <rect x="34" y="31" width="3" height="3" fill="#ece4d6" />
        <rect x="33" y="31" width="1" height="3" fill="#26201e" />
        <rect x="37" y="31" width="1" height="4" fill="#26201e" />
        <rect x="36" y="34" width="3" height="3" fill="#df8f4d" />
        <rect x="35" y="34" width="1" height="3" fill="#26201e" />
        <rect x="39" y="34" width="1" height="4" fill="#26201e" />
        <rect x="37" y="37" width="3" height="2" fill="#59606e" />
        <rect x="36" y="37" width="1" height="2" fill="#26201e" />
        <rect x="40" y="37" width="1" height="2" fill="#26201e" />
        <rect x="37" y="39" width="3" height="1" fill="#26201e" />
      </g>

      <!-- 帧 4：居中微右（回摆） -->
      <g class="tail-frame tail-f4">
        <rect x="31" y="28" width="3" height="1" fill="#26201e" />
        <rect x="31" y="29" width="3" height="3" fill="#ece4d6" />
        <rect x="30" y="29" width="1" height="4" fill="#26201e" />
        <rect x="34" y="29" width="1" height="4" fill="#26201e" />
        <rect x="32" y="32" width="3" height="3" fill="#ece4d6" />
        <rect x="31" y="32" width="1" height="4" fill="#26201e" />
        <rect x="35" y="32" width="1" height="4" fill="#26201e" />
        <rect x="32" y="35" width="3" height="2" fill="#df8f4d" />
        <rect x="32" y="37" width="3" height="2" fill="#59606e" />
        <rect x="31" y="36" width="1" height="3" fill="#26201e" />
        <rect x="35" y="36" width="1" height="3" fill="#26201e" />
        <rect x="32" y="39" width="3" height="1" fill="#26201e" />
      </g>
    </svg>
  </div>
</template>

<style scoped>
.pixel-cat-box {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 4px 0 12px;
  pointer-events: none;
}

.pixel-cat-svg {
  width: 224px;
  max-width: 100%;
  height: auto;
  display: block;
  image-rendering: pixelated;
  filter: drop-shadow(0 6px 14px rgba(0, 0, 0, 0.45));
}

.tail-frame {
  opacity: 0;
}

.tail-f1 {
  opacity: 1;
  animation: tailFrame1 1.6s steps(1, end) infinite;
}
.tail-f2 {
  animation: tailFrame2 1.6s steps(1, end) infinite;
}
.tail-f3 {
  animation: tailFrame3 1.6s steps(1, end) infinite;
}
.tail-f4 {
  animation: tailFrame4 1.6s steps(1, end) infinite;
}

@keyframes tailFrame1 {
  0%, 24.9% { opacity: 1; }
  25%, 100% { opacity: 0; }
}
@keyframes tailFrame2 {
  0%, 24.9% { opacity: 0; }
  25%, 49.9% { opacity: 1; }
  50%, 100% { opacity: 0; }
}
@keyframes tailFrame3 {
  0%, 49.9% { opacity: 0; }
  50%, 74.9% { opacity: 1; }
  75%, 100% { opacity: 0; }
}
@keyframes tailFrame4 {
  0%, 74.9% { opacity: 0; }
  75%, 100% { opacity: 1; }
}

@media (prefers-reduced-motion: reduce) {
  .tail-frame {
    animation: none !important;
  }
  .tail-f2 {
    opacity: 1 !important;
  }
}
</style>
