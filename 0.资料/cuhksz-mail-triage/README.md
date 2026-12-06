# cuhksz-mail-triage

港中深（香港中文大学（深圳））Outlook 邮箱整理工具：一条命令把收件箱按主题/发件人分到
八个固定文件夹，基于 Microsoft Graph + 设备码登录。

- **不需要** Azure 应用注册、管理员同意、应用密码
- **不落盘** 任何个人身份信息（学号/姓名/邮箱地址）
- token 本地 DPAPI 加密，`.gitignore` 已排除
- 依赖只有一个：`requests`

## 快速开始

```powershell
$SKILL = "<本目录>"
pip install requests
python "$SKILL\scripts\mailkit.py" login      # 浏览器输入 8 位码
python "$SKILL\scripts\triage.py"             # 预览
python "$SKILL\scripts\triage.py" --apply     # 执行
```

## 目录

```
SKILL.md                 给 AI agent 看的完整说明书（判定顺序、坑、隐私约定）
scripts/mailkit.py       Graph 客户端：login / whoami / folders / list / read / move / mark / search
scripts/triage.py        分桶引擎：--apply / --stats / --unmatched / --add "关键词=桶名"
scripts/rules.json       200+ 条主题规则（本校邮件攒出来的，可直接用）
```

## 八个桶

讲座与学术 · 活动与社团 · 校园通知与行政 · 课程与教务 · 就业与实习 · 图书馆与资源 ·
系统与IT通知 · 待定

分不掉的留在原地，不会硬塞「待定」；用 `--unmatched` 看还剩什么，`--add` 补规则。

## 判定优先级

1. 主题强制词（讲座 / Seminar / 评教 / 业界导师 …）
2. 发件人子串（BlackBoard 的 `bbnoreply@` 只能这样抓）
3. `rules.json` 主题片段

发件人不能说明"这封是干什么的"，所以主题关键词必须能翻盘——这条是被一封「防蛇安全提醒」
被误分进活动社团之后加上的。

## 常见问题

| 症状 | 处理 |
|---|---|
| 设备码页面要「管理员批准」 | 租户禁了用户同意，换自己的 client id（`OAUTH_CLIENT_ID`）或找 IT |
| 读信正常、发信 535 5.7.139 | Exchange Online 关了 SMTP AUTH，与读信无关 |
| `/me` 正常但 messages 全部 502/504 | 服务端故障，先测 `outlook.office.com/mail/` |
| 恢复后报 `Invalid token lifetime` | 重新 `login` |
| PowerShell 里 `$select` 消失 | 写成 `.py` 文件再跑 |

## 隐私

脚本与规则里没有学号、姓名、邮箱地址。请不要把抓取快照（`inbox.json` 之类，含真实发件人
与主题）提交到本仓库。
