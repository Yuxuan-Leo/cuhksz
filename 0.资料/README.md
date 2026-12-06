# 0.资料

通用资料与工具，跨课程复用。

## 内容

| 资源 | 说明 |
| --- | --- |
| [PPT模板](PPT模板/) | 港中深紫金配色的 Beamer 幻灯片模板，含编译好的 27 页预览 PDF |
| [邮件整理 Skill](cuhksz-mail-triage/) | 把学校 Outlook 收件箱按八个桶自动归类（Graph + 设备码登录，无需 Azure 注册），含 200+ 条规则 |
| [课件下载 Skill](bb-download/) | Blackboard 课程全量归档：遍历内容区、md5 去重、解包 zip、生成索引、与线上逐字节核对（参考 [Bradleymao2/bb-download](https://github.com/Bradleymao2/bb-download.git)） |
| [港中深 AI 平台](https://ai.cuhk.edu.cn/chat/) | 学校提供的 AI 对话平台，校园账号登录，学生每天有一定免费额度 |
| [彭总的 MAIR 资料汇总](https://my.feishu.cn/base/BSDDbHEenaFhrcsgAM1cT4zwnBc?table=tbl24T5urHUu6RqI&view=vewvjYIaEm) | 飞书多维表格，MAIR 相关材料汇总，内容较全但更新不太及时 |

## 港中深 AI 平台

学校提供的 AI 对话平台，用校园账号登录，**学生每天有一定的免费额度**（额度以页面显示为准）。

- 地址：<https://ai.cuhk.edu.cn/chat/>
- 日常用途：问答、代码辅助、论文润色、翻译、读文献时的快速解释
- 注意：不要在公共平台上传未公开的论文数据、实验代码里的敏感信息或他人隐私

> 额度、可用模型与登录方式以学校通知为准，这里只做记录。

## 彭总的 MAIR 资料汇总

- 飞书多维表格：<https://my.feishu.cn/base/BSDDbHEenaFhrcsgAM1cT4zwnBc?table=tbl24T5urHUu6RqI&view=vewvjYIaEm>
- 彭总整理的 MAIR 相关材料汇总，内容比较全，但**更新不太及时**，参考时留意时效；打开需要飞书登录与相应权限。

## 课件下载 Skill

把 Blackboard 上一门课的所有文件抓成本地归档，并证明它是完整的。

```powershell
$SKILL = "<本目录>\bb-download"
powershell -NoProfile -File "$SKILL\scripts\ensure-edge-cdp.ps1"   # 让 Edge 暴露调试端口，复用已登录会话
node "$SKILL\scripts\bb.mjs" crawl   --dir .
node "$SKILL\scripts\bb.mjs" download --dir . --dest course_content
python "$SKILL\scripts\bb_manifest.py" --dir . --dest course_content
node "$SKILL\scripts\bb.mjs" verify  --dir .
```

- 不碰密码：复用你浏览器里已登录的会话，cookie 只在内存里过一遍
- 幂等：按 md5 去重，已经有的文件直接 skip；课程 zip 解包后删掉 zip
- 完整：`verify` 会重新爬一遍再逐个下载比对 md5，不只是看本地有没有
- 参考实现：<https://github.com/Bradleymao2/bb-download.git>，本目录是港中深实战版（补了会话过期、独立 profile、headless CDP、端口冲突等踩坑）

细节与限制见 [bb-download/README.md](bb-download/README.md)。
## 邮件整理 Skill

把学校 Outlook 邮箱的收件箱整理成八个固定文件夹，一条命令预览、一条命令执行。

### 为什么不用密码 / 不用开发者账号

走微软 Graph 的**委托权限 + 设备码登录**，复用微软官方的公开客户端，所以：

- 不需要注册 Azure 应用，不需要管理员同意
- 不接触密码（用户自己在浏览器里登录）
- token 只存在本机，Windows 下用 DPAPI 加密

### 用法

```powershell
$SKILL = "<本目录>\cuhksz-mail-triage"
pip install requests
python "$SKILL\scripts\mailkit.py" login    # 浏览器输入 8 位码
python "$SKILL\scripts\triage.py"           # 预览
python "$SKILL\scripts\triage.py" --apply   # 执行
```

八个桶：讲座与学术、活动与社团、校园通知与行政、课程与教务、就业与实习、图书馆与资源、系统与IT通知、待定。
分不掉的邮件留在原地，用 `--unmatched` 查、用 `--add "关键词=桶名"` 补规则。

细节见 [cuhksz-mail-triage/SKILL.md](cuhksz-mail-triage/SKILL.md)。

> 仓库里只有脚本和主题规则，**不含任何学号、姓名或邮箱地址**。
