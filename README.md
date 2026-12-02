<div align="center">

# MySite (@jawstitch)

**基于 Vue 3 + Vite 与 Django 5.2 构建的个人站点**

[![Vue](https://img.shields.io/badge/Vue-3.5-4FC08D.svg?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-6.0-3178C6.svg?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Vite](https://img.shields.io/badge/Vite-8.4-646CFF.svg?style=flat-square&logo=vite&logoColor=white)](https://vitejs.dev/)
[![Django](https://img.shields.io/badge/Django-5.2-092E20.svg?style=flat-square&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-PolyForm--Noncommercial-blue.svg?style=flat-square)](LICENSE)

<p align="center">
  <a href="#项目概述">项目概述</a> •
  <a href="#功能特性">功能特性</a> •
  <a href="#路由架构">路由架构</a> •
  <a href="#本地开发">本地开发</a> •
  <a href="#开源协议与致谢">开源协议与致谢</a>
</p>

</div>

---

## 项目概述

本项目是采用前后端分离架构的个人博客与控制台系统：

- **前端（`blog/`）**：Vue 3 + TypeScript + Vite + Pinia + GSAP + Swiper + Markdown-it。
- **后端（`backend/`）**：Django 5.2 + `django-allauth`（Google OIDC & LINUX DO OAuth 2.0 严格单管理员鉴权，禁止公开注册），提供文章管理、留言审批、GitHub 提交与贡献统计、实时天气查询及与主站视觉统一的宣纸风管理后台。

---

## 功能特性

### 内容与阅读
- **Markdown 引擎**：支持 `markdown-it` + `highlight.js` 代码高亮与 KaTeX 数学公式渲染。
- **阅读进度记忆与阅读量统计**：自动持久化长文章滚动位置，并通过 Django `/api/views` 记录访问量。
- **动态粒子与宣纸风视觉**：保留开屏墨迹过渡动画、星海留言信标、相册书架灯箱与独立音乐播放器。

### 后台与鉴权
- **单管理员免密 OAuth 登录**：仅允许在服务端配置了 `OWNER_GOOGLE_EMAIL`（首次自动引导为免密超级管理员）或已显式绑定管理员账号的 `Google` / `LINUX DO` 账户登录，彻底关闭公开注册。
- **统一视觉风格后台**：自定义 Django Admin 与 Allauth 模板、静态样式表以及 `/sys-console-9273` 留言审核台，均采用主站同源宣纸底色 `#FAF7F2`、墨灰 `#2C2C2C` 与朱砂印章红 `#A82824`。

---

## 路由架构

| 路径 | 说明 |
| :--- | :--- |
| `/` | 站点主页（关于 / 文章 / 项目 / 相册 / 音乐） |
| `/articles` | 文章列表 |
| `/article/:id` | 文章详情页 |
| `/photos` | 相册画廊 |
| `/projects` | 项目与 GitHub 贡献墙 |
| `/player` | 独立音乐播放器 |
| `/about` | 关于与星海留言板 |
| `/sys-console-9273` | 留言审核控制台（需管理员 OAuth 登录） |
| `/admin/` | Django 管理后台（需管理员 OAuth 登录） |

---

## 项目结构

```text
Mysite/
├── blog/                         # Vue 3 + Vite 前端工程
│   ├── public/                   # 公共静态资源（字体分片与占位 SVG）
│   └── src/
│       ├── assets/               # 全局样式与占位资源
│       ├── config/               # 播放器配置
│       ├── modules/              # 首页、文章、项目、相册、音乐模块
│       ├── services/             # CSRF 等 API 工具
│       ├── stores/               # Pinia 状态管理
│       └── views/                # 顶层页面视图
├── backend/                      # Django 5.2 后端工程
│   ├── apps/
│   │   ├── accounts/             # 单管理员 OAuth 适配器 & LINUX DO Provider
│   │   ├── articles/             # 文章、标签、配图与阅读量 API
│   │   ├── signals/              # 留言提交与审核 API
│   │   └── integrations/         # 天气与 GitHub 统计/提交记录同步
│   ├── config/settings/          # base / dev / prod 分环境配置
│   ├── static/                   # 自定义后台 CSS
│   └── templates/                # 统一风格的 Admin & Allauth 模板
└── .github/workflows/ci.yml      # GitHub Actions 前后端 CI
```

---

## 本地开发

### 1. 配置环境变量

```bash
cp backend/.env.example backend/.env
```

按需填写 `OWNER_GOOGLE_EMAIL`、`GOOGLE_CLIENT_ID`、`GOOGLE_CLIENT_SECRET`（以及可选的 `LINUXDO_CLIENT_ID`、`GITHUB_USERNAME`）。

### 2. 启动后端（推荐 Conda Python 3.12）

```bash
cd backend
./.conda/bin/python manage.py migrate
./.conda/bin/python manage.py seed_sample_articles
./.conda/bin/python manage.py runserver 127.0.0.1:8000
```

### 3. 启动前端

```bash
cd blog
npm install
npm run dev
```

访问 `http://127.0.0.1:5173`（Vite 已配置将 `/api`、`/admin`、`/accounts`、`/media`、`/static` 代理至 Django 端口 `8000`）。

### 4. 运行测试与构建验证

```bash
# 后端检查与测试
cd backend && ./.conda/bin/python manage.py check && ./.conda/bin/python manage.py test -v 2

# 前端类型检查与生产构建
cd blog && npm run type-check && npm run build
```

---

## 开源协议与致谢

- 本项目前端基础结构与视觉框架衍生自 [`white66-7/blog`](https://github.com/white66-7/blog)，遵循原仓库的 **PolyForm Noncommercial License 1.0.0**（详见 [LICENSE](LICENSE)）。
- 本仓库已清除原作者的所有个人文章、摄影、音频、Git 提交历史与个人信息，并重写了 Django 5.2 后端与统一风格的管理界面。仅限个人学习与非商业用途。
