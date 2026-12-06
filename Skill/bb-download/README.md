# bb-download（指向上游）

Blackboard 一门课的全量归档工具：从**已登录的浏览器会话**（Edge + CDP）解析课程，遍历所有
内容区与文件夹，下载全部附件并做 md5 去重，解包课程 zip，把散落的多文件作业归组，生成
README 索引，最后与线上逐字节核对覆盖度。

上游项目：<https://github.com/Bradleymao2/bb-download.git>（MIT）

> 本目录只是一个入口卡片，**没有复制上游代码**——上游更新较快，复制进来必然过期，
> 也会让"这份代码到底是谁的"变得含糊。要装请看下面的命令。

## 安装

```powershell
$SKILLS = "$env:USERPROFILE\.dsh\skills"
git clone https://github.com/Bradleymao2/bb-download.git "$SKILLS\bb-download"
pip install -r "$SKILLS\bb-download\requirements.txt"   # 若有
npm i puppeteer-core                                     # 脚本用全局 fetch + puppeteer-core
```

装好后 DSH 下一次新开会话就能看到 `bb-download` 技能；在任意工作区说
「把 6244 课程的所有 content 下载下来」即可触发。

## 在港中深用的流程（本地实践）

```powershell
$SKILL = "$env:USERPROFILE\.dsh\skills\bb-download"
powershell -NoProfile -File "$SKILL\scripts\ensure-edge-cdp.ps1"   # 让 Edge 暴露调试端口，复用已登录会话
node "$SKILL\scripts\bb.mjs" crawl    --dir .                      # 解析课程树
node "$SKILL\scripts\bb.mjs" download --dir . --dest course_content # 下载（md5 去重，已存在跳过）
python "$SKILL\scripts\bb_manifest.py" --dir . --dest course_content # 生成索引
node "$SKILL\scripts\bb.mjs" verify   --dir .                      # 与线上核对，确认 100% 覆盖
```

中间状态写在 `<workspace>\_bb_sync\`（`course.json` / `tree.json` / `results.json` / `moves.json` /
`verify_fetch.json`）。这些文件含真实课程与文件名，**不要提交**。

## 坑

- **去重是按 md5 扫整个工作区**的。归档多了之后（比如 10 GB 以上）单次扫描会明显变慢，
  `--dir` 尽量指向具体课程子目录，而不是工作区根。
- 需要 Edge 已登录 Blackboard；cookie 只在内存里过一遍，不落盘。
- 只支持 Windows（`ensure-edge-cdp.ps1` 依赖 Windows 路径与 Edge 安装位置）。
- 课程页面若用了 iframe 或第三方面板，个别条目会漏，`verify` 里会显示为未覆盖，按提示补抓即可。

## 为什么链接而不是内置

本仓库早期曾把整个技能复制进 `0.资料/bb-download/`，随后又撤掉了：上游是活跃的第三方项目，
复制品很快就不是"最新版"，而使用者真正需要的是能工作的版本。这个卡片保留下来，是为了让
「仓库里有哪些技能」这件事仍然一目了然。
