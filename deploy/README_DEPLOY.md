# Mysite 运行与部署指南（Vue 3 + Django 5.2）

## 一、本地开发快速启动（SQLite 降级模式）

### 1. 启动 Django 5.2 后端
已创建 Conda Python 3.12 环境：`backend/.conda`

```bash
cd backend
./.conda/bin/python manage.py migrate
./.conda/bin/python manage.py seed_sample_articles
./.conda/bin/python manage.py createsuperuser   # 创建站主唯一后台账号
./.conda/bin/python manage.py runserver 127.0.0.1:8000
```

### 2. 启动 Vue 3 前端
```bash
cd blog
npm run dev
```
访问：`http://127.0.0.1:5173/`（所有 `/api`、`/admin`、`/accounts`、`/media` 自动代理到 `127.0.0.1:8000`）。

---

## 二、绑定 Google + LINUX DO（仅站主本人登录）

1. 在 `backend/.env`（参考 `backend/.env.example`）填入：
   - `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET`（Google Cloud 登记回调：`https://你的域名/accounts/google/login/callback/`，本地用 `http://127.0.0.1:8000/accounts/google/login/callback/`）
   - `LINUXDO_CLIENT_ID` / `LINUXDO_CLIENT_SECRET`（LINUX DO Connect 登记回调：`https://你的域名/accounts/linuxdo/login/callback/`）
2. 本地首次绑定流程：
   - 保持 `ALLOW_DEV_PASSWORD_LOGIN=True`，使用上面创建的 superuser 登录 `/admin/`；
   - 点击右上角 **「绑定 Google / LINUX DO」**（`/accounts/3rdparty/`），分别完成一次 Google 与 LINUX DO 授权绑定；
   - 绑定完成后将 `ALLOW_DEV_PASSWORD_LOGIN=False`，之后 `/admin/login/` 与 `/sys-console-9273` 只展示双 OAuth 登录按钮，且任何未绑定账号一律被拒绝，不会自动注册。

---

## 三、2C2G 50G 服务器生产部署要点

1. **开启 2G Swap**，并在本地构建前端产物后上传 `blog/dist/`（避免在 2C2G 上运行 `vite build`）。
2. 启动数据库（若用 Docker）：`docker compose up -d postgres`。
3. 后端使用 `DJANGO_SETTINGS_MODULE=config.settings.prod`，执行 `migrate` 与 `collectstatic`，用 Gunicorn 仅开 2 个 worker：
   ```bash
   gunicorn config.wsgi:application --bind 127.0.0.1:8000 --workers 2 --threads 2
   ```
4. 配置每日定时任务同步 GitHub 提交记录：
   ```bash
   0 3 * * * cd /var/www/mysite/backend && ./.conda/bin/python manage.py sync_github_commits
   ```
5. Nginx 参考 [nginx.conf](file:///Users/jawstitch/Documents/PROJECT/Mysite/deploy/nginx.conf)。

> **版权提醒**：依据上游 `LICENSE`，公开部署前请将 `blog/src/date/md/`、`blog/public/` 等原作者个人文章、照片、音频与个人资料替换为你自己的原创内容与素材。

## 四、jawstitch.top 自动发布

推送或合并到 `main` 后，在 GitHub Actions 的 **CI → Deploy jawstitch.top** 查看结果。前端构建和 Django 检查都通过后，GitHub 将本次构建的前端产物通过 SSH 发送到服务器。服务器核对提交 SHA，安装后端生产依赖，备份 PostgreSQL，收集静态文件并执行迁移，然后切换发布目录、重启 Gunicorn，并验证首页和文章 API。PR 只运行检查。

生产配置位于 `/etc/mysite-prod/app.env`，上传文件位于 `/var/lib/mysite-web/media`。当前发布目录可用 `readlink -f /srv/mysite-releases/auto/current` 查看。切换后健康检查失败会切回上一版应用。数据库保留已执行的迁移，发布涉及删表、删列时应分阶段迁移。迁移前的备份保存在 `/var/backups/mysite/auto/`。

`deploy/production/` 保存服务器已安装的发布脚本、systemd 单元和 sudoers 配置。修改这些运维文件后需由服务器管理员安装；前后端业务代码由工作流自动发布。
