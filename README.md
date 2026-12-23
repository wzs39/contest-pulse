# 赛历脉冲 · 大学生竞赛实时状态监控台（GitHub Pages 长期部署版）

本压缩包可直接部署到 **GitHub Pages**（完全免费、永久公开访问），同时自带 **GitHub Actions 每日定时更新**与 `contests.json` 集中维护能力。

## 3 步上线（约 2 分钟）

1. **新建公开仓库**：登录 GitHub，新建一个 **Public** 仓库（例如 `contest-pulse`）。
2. **上传全部文件**：解压本压缩包，将里面的全部文件和文件夹（`index.html`、`contests.json`、`live_cf.json`、`scripts/`、`.github/`）推送到仓库 `main` 分支（可用 Git 推送，或在网页端 `Add file -> Upload files` 上传）。
3. **开启 GitHub Pages**：
   - 打开仓库 **Settings → Pages**
   - **Source** 选 `Deploy from a branch`，**Branch** 选 `main` / `/ (root)`，点击 **Save**。
   - 等待 1–2 分钟，页面顶部就会出现你的永久公开网址：
     `https://<你的GitHub用户名>.github.io/<仓库名>/`

## 日常如何更新给所有访问者看？

- **自动更新**：仓库内的 `.github/workflows/update-contests.yml` 会在每天北京时间 08:00 自动抓取最新 Codeforces 赛事并更新 `live_cf.json`（首次上传后可在仓库 **Actions** 页面手动点一次 `Run workflow` 测试）。
- **手动维护全员可见的赛程**：直接在 GitHub 网页端编辑 `contests.json`（在 `overrides` 中更新已有赛事日期，或在 `extraContests` 中新增校赛/省赛），Commit 后所有打开你网址的同学刷新即可同步。
- **国内访问加速（可选）**：如果希望国内同学打开更快，可以直接用同一个 GitHub 仓库在 [Cloudflare Pages](https://dash.cloudflare.com/) 一键关联部署，以后每次改 GitHub 都会自动同步上线。
