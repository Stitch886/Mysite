<!-- src/modules/bloghome/views/AdminSignals.vue -->
<template>
  <div class="admin-wrapper">
    <div v-if="!isLogin" class="auth-card">
      <div class="auth-header">
        <div class="brand-row">
          <div class="brand-left">
            <img :src="avatarImg" alt="友人帐头像" class="brand-avatar" />
            <h3>友人帐 · 留言审核</h3>
          </div>
          <span class="seal-tag">@jawstitch</span>
        </div>
        <p class="auth-sub">仅限已授权的站主身份登录管理，星海来信需审后展示</p>
      </div>

      <div class="auth-form">
        <span v-if="errorTip" class="error-tip">{{ errorTip }}</span>

        <form v-if="googleEnabled" method="post" action="/accounts/google/login/?next=/sys-console-9273">
          <input type="hidden" name="csrfmiddlewaretoken" :value="csrfToken" />
          <button type="submit" class="submit-btn" :disabled="isLoading">
            使用 Google 账号登录 ↗
          </button>
        </form>
        <button v-else type="button" class="submit-btn" disabled>
          Google 登录未配置
        </button>

        <form v-if="linuxdoEnabled" method="post" action="/accounts/linuxdo/login/?next=/sys-console-9273">
          <input type="hidden" name="csrfmiddlewaretoken" :value="csrfToken" />
          <button type="submit" class="submit-btn submit-btn--ink" :disabled="isLoading">
            使用 LINUX DO 登录 ↗
          </button>
        </form>
        <button v-else type="button" class="submit-btn" disabled>
          LINUX DO 登录未配置
        </button>

        <div class="auth-footer-links">
          <a href="/" class="admin-link">← 返回博客首页</a>
          <a href="/admin/" class="admin-link">Django 内容后台 →</a>
        </div>
      </div>
    </div>

    <!-- 2. 已验证：宣纸书卷审核台 -->
    <div v-else class="console-box">
      <!-- 顶栏控制条 -->
      <div class="top-bar">
        <div class="title-group">
          <img :src="avatarImg" alt="友人帐头像" class="brand-avatar" />
          <div>
            <div class="title-line">
              <h2>星海来信 · 审核台</h2>
              <span class="count-badge">{{ list.length }}</span>
              <span v-if="ownerName" class="owner-badge">@{{ ownerName }}</span>
            </div>
            <p class="top-sub">审核通过的留言将点亮「关于」页面的森林星海信标</p>
          </div>
        </div>

        <div class="top-actions">
          <a href="/admin/" class="icon-btn" title="Django 后台">内容后台</a>
          <a href="/accounts/3rdparty/" class="icon-btn" title="账号绑定">账号绑定</a>
          <a href="/" class="icon-btn" title="博客首页">首页</a>
          <button class="icon-btn" @click="fetchList" :disabled="isLoading" title="刷新列表">
            {{ isLoading ? '...' : '刷新 ⟳' }}
          </button>
          <button class="icon-btn logout" @click="handleLogout" title="退出管理">
            退出
          </button>
        </div>
      </div>

      <!-- 空状态 -->
      <div v-if="list.length === 0 && !isLoading" class="empty-state">
        <span class="empty-icon">✓</span>
        <p>暂无待审核项</p>
      </div>

      <!-- 留言列表 -->
      <TransitionGroup name="item-fade" tag="div" class="signal-list">
        <div v-for="item in list" :key="item._id" class="signal-card">
          <div class="card-main">
            <div class="meta-line">
              <span class="sender-name">{{ item.source }}</span>
              <span class="meta-divider">/</span>
              <span class="meta-text">{{ item.date }}</span>
              <span v-if="item.clientIp" class="meta-ip">IP: {{ item.clientIp }}</span>
              <span v-if="item.freq" class="meta-freq">{{ item.freq }}</span>
            </div>
            
            <p class="message-content smiley-font">{{ item.message }}</p>
          </div>

          <!-- 操作按钮区 -->
          <div class="card-actions">
            <button 
              class="action-btn approve" 
              @click="review(item._id, 'approved')"
              :disabled="actionLoadingId === item._id"
            >
              通过
            </button>
            <button 
              class="action-btn reject" 
              @click="review(item._id, 'rejected')"
              :disabled="actionLoadingId === item._id"
            >
              拒绝
            </button>
          </div>
        </div>
      </TransitionGroup>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getCookie } from '@/services/csrf'
import avatarImg from '@/assets/natsume/avatar.svg'

interface PendingSignal {
  _id: string
  id?: number
  source: string
  message: string
  freq?: string
  date: string
  clientIp?: string
}

const isLogin = ref(false)
const isLoading = ref(false)
const errorTip = ref('')
const list = ref<PendingSignal[]>([])
const actionLoadingId = ref('')
const ownerName = ref('')
const googleEnabled = ref(false)
const linuxdoEnabled = ref(false)
const csrfToken = ref('')

const checkSession = async () => {
  isLoading.value = true
  errorTip.value = ''
  try {
    const res = await fetch('/api/auth/me', { credentials: 'same-origin' })
    const data = await res.json()
    csrfToken.value = getCookie('csrftoken')
    googleEnabled.value = Boolean(data.googleEnabled)
    linuxdoEnabled.value = Boolean(data.linuxdoEnabled)

    if (res.ok && data.authenticated && data.isStaff) {
      ownerName.value = data.username || ''
      isLogin.value = true
      await fetchList()
    } else {
      isLogin.value = false
      list.value = []
    }
  } catch {
    errorTip.value = '网络连接异常，请稍后再试'
    isLogin.value = false
  } finally {
    isLoading.value = false
  }
}

// 刷新列表
const fetchList = async () => {
  isLoading.value = true
  try {
    const res = await fetch('/api/signals?scope=pending', {
      credentials: 'same-origin'
    })
    const data = await res.json()
    if (res.ok && data.success) {
      list.value = data.data || []
    } else {
      isLogin.value = false
      list.value = []
    }
  } catch {
    // 静默失败
  } finally {
    isLoading.value = false
  }
}

// 审核操作 (通过 / 拒绝)
const review = async (id: string, status: 'approved' | 'rejected') => {
  actionLoadingId.value = id
  try {
    const token = getCookie('csrftoken') || csrfToken.value
    const res = await fetch('/api/signals', {
      method: 'PATCH',
      credentials: 'same-origin',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': token
      },
      body: JSON.stringify({ id, status })
    })
    const data = await res.json()
    if (res.ok && data.success) {
      list.value = list.value.filter(item => item._id !== id)
    } else {
      alert(data.error || '操作失败')
    }
  } catch {
    alert('网络请求失败')
  } finally {
    actionLoadingId.value = ''
  }
}

// 退出管理
const handleLogout = async () => {
  const token = getCookie('csrftoken') || csrfToken.value
  try {
    await fetch('/api/auth/logout', {
      method: 'POST',
      credentials: 'same-origin',
      headers: { 'X-CSRFToken': token }
    })
  } catch {
    // ignore
  }
  isLogin.value = false
  ownerName.value = ''
  list.value = []
  errorTip.value = ''
}

onMounted(() => {
  checkSession()
})
</script>

<style scoped>
/* 还原系统鼠标 */
.admin-wrapper,
.admin-wrapper * {
  cursor: auto !important;
}

button {
  cursor: pointer !important;
}

.smiley-font {
  font-family: 'Smiley Sans', 'SmileySans-Oblique', '得意黑', sans-serif;
  letter-spacing: 0.04em;
}

/* 全局容器背景：统一宣纸暖白底 + 微噪点质感 */
.admin-wrapper {
  min-height: 100vh;
  background-color: #faf7f2;
  background-image:
    radial-gradient(ellipse at 50% -10%, rgba(255, 244, 224, 0.7), transparent 65%),
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='4'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)' opacity='.08'/%3E%3C/svg%3E");
  color: #2c2c2c;
  display: flex;
  justify-content: center;
  padding: 64px 20px;
  box-sizing: border-box;
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans SC", "Segoe UI", Roboto, sans-serif;
}

/* ================= 1. 登录卡片 ================= */
.auth-card {
  width: 100%;
  max-width: 390px;
  margin-top: 64px;
  background: rgba(255, 255, 255, 0.94);
  border: 1px solid rgba(44, 44, 44, 0.08);
  border-radius: 20px;
  padding: 32px 28px;
  box-shadow: 0 20px 48px rgba(44, 44, 44, 0.07);
  height: fit-content;
}

.brand-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}

.brand-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.brand-avatar {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  object-fit: cover;
  border: 1px solid rgba(44, 44, 44, 0.12);
  background: #faf7f2;
  flex-shrink: 0;
}

.submit-btn--ink {
  background: #2c2c2c;
  color: #faf7f2;
  border-color: #2c2c2c;
}

.auth-footer-links {
  display: flex;
  justify-content: space-between;
  margin-top: 10px;
  padding-top: 12px;
  border-top: 1px solid rgba(44, 44, 44, 0.08);
}

.title-line {
  display: flex;
  align-items: center;
  gap: 8px;
}

.top-sub {
  margin: 3px 0 0;
  font-size: 12px;
  color: #756c61;
}

.seal-tag {
  display: inline-flex;
  align-items: center;
  padding: 2px 8px;
  border-radius: 4px;
  background: #a82824;
  color: #faf7f2;
  font-size: 11px;
  font-weight: 700;
  transform: rotate(-3deg);
}

.auth-header h3 {
  font-size: 19px;
  font-weight: 700;
  margin: 0;
  color: #2c2c2c;
}

.auth-sub {
  font-size: 12.5px;
  color: #6b655d;
  margin: 0 0 22px 0;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.error-tip {
  font-size: 12px;
  color: #b91c1c;
  line-height: 1.4;
}

.submit-btn {
  width: 100%;
  background: #faf7f2;
  border: 1px solid rgba(44, 44, 44, 0.14);
  color: #2c2c2c;
  padding: 11px 14px;
  border-radius: 12px;
  font-size: 13.5px;
  font-weight: 600;
  transition: all 0.24s cubic-bezier(0.22, 1, 0.36, 1);
}

.submit-btn:hover:not(:disabled) {
  background: #2c2c2c;
  color: #faf7f2;
  border-color: #2c2c2c;
  transform: translateY(-2px);
  box-shadow: 0 8px 18px rgba(44, 44, 44, 0.1);
}

.submit-btn:disabled {
  opacity: 0.45;
  cursor: not-allowed !important;
}

.admin-link {
  display: block;
  text-align: center;
  margin-top: 8px;
  font-size: 12px;
  color: #6b655d;
  text-decoration: none;
  transition: color 0.2s ease;
}

.admin-link:hover {
  color: #a82824;
}

.owner-badge {
  font-size: 11px;
  color: #a82824;
  background: rgba(168, 40, 36, 0.08);
  padding: 2px 8px;
  border-radius: 999px;
  font-weight: 600;
}

/* ================= 2. 审核工作台 ================= */
.console-box {
  width: 100%;
  max-width: 780px;
}

.top-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 14px;
  margin-bottom: 24px;
  padding: 18px 22px;
  background: rgba(255, 255, 255, 0.94);
  border: 1px solid rgba(44, 44, 44, 0.08);
  border-radius: 18px;
  box-shadow: 0 10px 28px rgba(44, 38, 28, 0.05);
}

.title-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.title-group h2 {
  font-size: 18px;
  font-weight: 700;
  margin: 0;
  color: #2c2c2c;
  letter-spacing: 0.3px;
}

.count-badge {
  font-size: 11px;
  font-family: monospace;
  background: rgba(44, 44, 44, 0.08);
  color: #2c2c2c;
  padding: 2px 8px;
  border-radius: 12px;
  font-weight: 600;
}

.top-actions {
  display: flex;
  gap: 8px;
  align-items: center;
}

.icon-btn {
  background: #faf7f2;
  border: 1px solid rgba(44, 44, 44, 0.14);
  color: #2c2c2c;
  font-size: 12px;
  font-weight: 600;
  padding: 6px 12px;
  border-radius: 8px;
  text-decoration: none;
  transition: all 0.2s ease;
}

.icon-btn:hover {
  color: #faf7f2;
  border-color: #2c2c2c;
  background: #2c2c2c;
}

.icon-btn.logout:hover {
  color: #faf7f2;
  border-color: #a82824;
  background: #a82824;
}

/* 列表卡片 */
.signal-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.signal-card {
  background: rgba(255, 255, 255, 0.94);
  border: 1px solid rgba(44, 44, 44, 0.08);
  border-radius: 16px;
  padding: 16px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  box-shadow: 0 6px 20px rgba(44, 44, 44, 0.04);
  transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.2s ease;
}

.signal-card:hover {
  transform: translateY(-2px);
  border-color: rgba(44, 44, 44, 0.18);
}

.card-main {
  flex: 1;
  min-width: 0;
}

.meta-line {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 6px;
  font-size: 11px;
  color: #6b655d;
  margin-bottom: 6px;
}

.sender-name {
  color: #2c2c2c;
  font-weight: 600;
}

.meta-divider {
  color: rgba(44, 44, 44, 0.25);
}

.meta-ip, .meta-freq {
  font-family: monospace;
  font-size: 10px;
  color: #8a8278;
}

.message-content {
  margin: 0;
  font-size: 16px;
  color: #2c2c2c;
  line-height: 1.45;
  word-break: break-word;
}

/* 操作按钮 */
.card-actions {
  display: flex;
  gap: 8px;
  flex-shrink: 0;
}

.action-btn {
  background: #faf7f2;
  padding: 7px 14px;
  font-size: 12px;
  font-weight: 600;
  border-radius: 8px;
  border: 1px solid rgba(44, 44, 44, 0.12);
  transition: all 0.2s ease;
}

.action-btn.approve {
  border-color: rgba(16, 185, 129, 0.35);
  color: #047857;
  background: rgba(16, 185, 129, 0.08);
}

.action-btn.approve:hover:not(:disabled) {
  background: #059669;
  color: #ffffff;
  border-color: #059669;
}

.action-btn.reject {
  border-color: rgba(168, 40, 36, 0.25);
  color: #a82824;
  background: rgba(168, 40, 36, 0.06);
}

.action-btn.reject:hover:not(:disabled) {
  border-color: #a82824;
  color: #ffffff;
  background: #a82824;
}

.action-btn:disabled {
  opacity: 0.35;
  cursor: not-allowed !important;
}

/* 空状态提示 */
.empty-state {
  text-align: center;
  padding: 64px 0;
  background: rgba(255, 255, 255, 0.8);
  border: 1px solid rgba(44, 44, 44, 0.08);
  border-radius: 16px;
  color: #6b655d;
  font-size: 13px;
}

.empty-icon {
  display: inline-block;
  font-size: 22px;
  margin-bottom: 8px;
  color: #a82824;
}

/* 列表项移除动画 */
.item-fade-leave-active {
  transition: all 0.25s ease;
}

.item-fade-leave-to {
  opacity: 0;
  transform: translateX(12px);
}
</style>