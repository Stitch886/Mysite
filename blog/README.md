# MySite Frontend (`blog/`)

基于 **Vue 3 + TypeScript + Vite** 的个人站点前端工程，接口与后台管理由根目录 `backend/`（Django 5.2）提供。

## 本地开发

```bash
npm install
npm run dev
```

开发服务器默认监听 `5173` 端口，并通过 `vite.config.ts` 将 `/api`、`/admin`、`/accounts`、`/media`、`/static` 代理至本地 Django 服务（`http://127.0.0.1:8000`）。

## 类型检查与生产构建

```bash
npm run type-check
npm run build
```
