# bb-download（港中深提炼版）

把 Blackboard 上**一门课的全部文件**抓成本地归档：遍历每个内容区与文件夹、下载所有附件、按 md5 去重、自动解包课程 zip、生成 README 索引，最后把归档与线上逐字节核对一遍。

> **参考 / 来源**
>
> 本项目提炼自 **<https://github.com/Bradleymao2/bb-download.git>**（MIT，Copyright (c) 2026 bb-download contributors）。
> 脚本主体来自上游，本目录做的是：① 面向港中深 `bb.cuhk.edu.cn` 的实战补充与踩坑记录；② 补一份中文说明；
> ③ 保留 LICENSE 与 package.json 的 `repository` 指向，方便回到上游看原始提交。
>
> 上游仓库：<https://github.com/Bradleymao2/bb-download> · 英文原始说明见其仓库首页。

## 它解决什么

1. **内嵌浏览器驱动不了。** 很多 agent 客户端自带侧边浏览器，宿主进程不暴露调试端口、拒绝下载、打包版还关掉 DevTools。唯一可行的路是接管用户**自己登录过的** Edge（`--remote-debugging-port`），cookie 只在内存里过一遍，不落盘。
2. **每周重下一遍同样的 30 个文件没有意义。** 工具会对磁盘上已有文件做 md5 去重、跳过；课程 zip 解包后删掉 zip；也能把散落在别处的旧副本"归档"进来，而不是留一堆重复。

## 目录结构

```
<工作区>/
├── course_content/          <- 归档，镜像课程菜单
│   ├── Content/
│   ├── Assessment Scheme/
│   └── README.md            <- 自动生成的索引：目录树 + 每个条目状态
└── _bb_sync/                <- 状态：course.json tree.json results.json moves.json verify_fetch.json
```

## 环境要求

| | |
|---|---|
| 系统 | Windows（CDP 助手用 PowerShell + Edge） |
| 浏览器 | Microsoft Edge，且该 profile 已登录 Blackboard |
| Node | 18+ 与 `puppeteer-core`（`npm i puppeteer-core`，或用 `PUPPETEER_CORE_PATH` 指向已有安装） |
| Python | 3.x，仅标准库 |

## 快速上手

```powershell
$SKILL = "E:\path\to\0.资料\bb-download"
$NODE  = "node"
$PY    = "python"
$HOST  = "https://bb.cuhk.edu.cn"

# 1) 让 Edge 暴露调试端口（已在跑就直接附着；需要重启时会重启，登录态保留，标签页可能要 Ctrl+Shift+T）
powershell -NoProfile -File "$SKILL\scripts\ensure-edge-cdp.ps1"

# 2) 从课程列表里认出课程编号 -> _bb_sync/course.json
& $NODE "$SKILL\scripts\bb.mjs" resolve --dir . --course-code 5001 --host $HOST

# 3) 先只看结构 -> _bb_sync/tree.json
& $NODE "$SKILL\scripts\bb.mjs" crawl --dir .

# 4) 下载（去重开启，课程 zip 自动解包后删除）
& $NODE "$SKILL\scripts\bb.mjs" download --dir . --dest course_content

# 5) 可选：把散落各处的旧副本归档进来 / 多文件条目分组
& $PY "$SKILL\scripts\bb_archive.py" --dir . --dest course_content

# 6) 生成索引
& $PY "$SKILL\scripts\bb_manifest.py" --dir . --dest course_content

# 7) 证明它是完整的
& $NODE "$SKILL\scripts\bb.mjs" verify --dir .
& $PY "$SKILL\scripts\bb_verify_local.py" --dir . --dest course_content
```

第 7 步没通过之前，**不要说"已经抓完了"**。`verify` 会重新爬一遍再逐个下载比对 md5，既能发现"漏了一个文件"，也能发现"复制之后线上又改了"。

## 配置项

| 环境变量 | 默认 | 含义 |
|---|---|---|
| `BB_HOST` | — | 默认 Blackboard 地址（否则用 `--host`） |
| `DSH_CDP_URL` | `http://127.0.0.1:9222` | 已登录浏览器的 CDP 地址；端口被占用时改成 9223/9225 等 |
| `PUPPETEER_CORE_PATH` | 自动探测 | `puppeteer-core` 的安装位置 |
| `PYTHON` | 自动探测 | 解包 zip 用的 python |

## 脚本

| 脚本 | 作用 |
|---|---|
| `scripts/ensure-edge-cdp.ps1` | 附着到，或带 `--remote-debugging-port` 重启 Edge |
| `scripts/bb.mjs` | `resolve` / `crawl` / `download` / `verify` |
| `scripts/bb_archive.py` | 把已在磁盘的副本归档进目标目录、条目分组、记录 `moves.json` |
| `scripts/bb_manifest.py` | 生成 `<dest>/README.md` 索引 |
| `scripts/bb_verify_local.py` | 本地 + 解包后的一致性核对 |

## 港中深（bb.cuhk.edu.cn）实战要点

这些都是实际跑了一学期总结出来的，上游文档里没有：

1. **会话寿命很短。** BB 的 `JSESSIONID` 是 session cookie，Edge 一重启就没了。`--restore-last-session` 能救回一部分，超过约 5 天基本必然要人重新登录。脚本报登录页时，让用户在那个带调试端口的窗口里登一次，再确认页面标题含 `Welcome, <姓名>`。
2. **默认 profile 不能开调试端口。** Chromium 136+ 对默认 profile 禁了 `--remote-debugging-port`。常见做法是把 `User Data` 下的 `Local State`、`Default\Preferences`、`Default\Secure Preferences`、`Default\Network\Cookies` 复制到一个独立目录，用它当 `--user-data-dir`（Edge 关闭时才能复制，运行中 Cookies 被独占锁）。
3. **窗口会自己没。** 桌面实例被关/崩溃后端口就没了，`msedge.exe` 进程却还挂着一堆。用 `--headless=new` 起同一个 profile 更稳，下载走页面内 fetch，不需要看得见的窗口：

   ```powershell
   Start-Process msedge.exe -ArgumentList '--headless=new','--disable-gpu',
     '--remote-debugging-port=9225','--remote-allow-origins=*',
     '--user-data-dir=E:\...\.edge-cdp2','about:blank'
   $env:DSH_CDP_URL='http://127.0.0.1:9225'
   ```

4. **9222 常被别人占。** 端口冲突时连上去的是另一个浏览器，BB 永远是 Guest。先 `Invoke-RestMethod http://127.0.0.1:9222/json/version` 看它到底是不是你的实例，或者干脆换端口。
5. **`~$xxx.pptx` 会让 manifest 崩。** 用户用 Office 打开着某个课件时，目录里会多一个锁文件，`bb_manifest.py` 读它会 `PermissionError`。关掉 Office 或跳过该文件再跑。
6. **别让两个同步同时跑。** 同一个 CDP 端口上两个会话会互抢标签页，表现为大量 `status=error reason=terminated`，重跑一次（已下载的会 skip）即可。
7. **中文与编码。** PowerShell 的 `Set-Content -Encoding UTF8` 会写 BOM，Python 侧按 `utf-8-sig` 读；含中文或 `&` 的路径在 PowerShell 里用 `-LiteralPath`。

## 一个学期下来养成的用法

- 每门课单独一个工作区目录（`<课程>/course_content` + `<课程>/_bb_sync`），`--dir` 指向它，`--dest course_content`。这样 md5 去重只在本课程内扫，不会把别门课的同名文件当成"已存在"。
- 每次同步前把 `_bb_sync\{tree,results,verify_fetch}.json` 备份成 `prev_*.json`，再跑 `crawl`，用一个小脚本把两次树展平成 `区 || 条目 || 文件名` 做差集——这样能给用户逐条讲"新增了什么、哪个文件被替换了"。
- 课程侧的 `README.md` 由 `bb_manifest.py` 生成，跨课程的汇总另写一份 `INDEX.md`（课 → 文件数 / 体积 / 覆盖率 / 更新记录）。

## 限制

- 只覆盖 Blackboard **Original**（`listContent.jsp`）。**Ultra** 课程（`/ultra/course` 单页应用）抓不到：需要在 CDP 页面里渲染大纲，从 DOM 取附件链接，再用页面内 `fetch` 下载——cookie/CDP 那套一样能用。
- 上游只在一个部署上验证过，课程菜单的 DOM 结构会随版本变。`crawl` 报"没有内容区"时，看 `_bb_sync/tree.json` 并调整 `bb.mjs` 里的菜单选择器。
- 下载是串行的，故意对 LMS 温和一点。

## 安全与合规

- 只对**自己的**账号、自己选修的课程使用。
- 不接触也不保存密码：工具复用你已有的浏览器会话，cookie 只在内存里，不写盘。
- 院系有没有额外规定、课程材料有没有版权限制都要自己看；**不要把课件、数据集、考题二次分发**。

## License

MIT —— 见 [LICENSE](LICENSE)。版权归上游 bb-download contributors，本目录内容同样以 MIT 发布。
