---
name: cuhksz-mail-triage
description: >-
  Triage a CUHK-Shenzhen (香港中文大学（深圳）) Outlook / Microsoft 365 mailbox into fixed
  folders using subject-keyword and sender rules, over Microsoft Graph with device-code login.
  Use this whenever the user wants to clean up, sort, organise, file, or archive their school
  mail — e.g. "整理邮件", "帮我整理一下邮箱", "把收件箱清一下", "triage my inbox", "sort my school
  emails into folders", "把已删除邮件恢复并归类", or asks where a specific school email went.
  Also use it to read or search the mailbox from the command line when the mail client is
  unavailable, and when a mail plugin (dsh-email / IMAP) is unconfigured — this path needs no
  app registration, no admin consent, and no password.
---

# CUHK-SZ Mail Triage

把学校 Outlook 邮箱按固定几个桶整理好：一条命令预览、一条命令执行，跑完收件箱清零。
全部走 Microsoft Graph 的**委托权限**，用微软官方公开客户端的设备码登录 —— **不需要注册
Azure 应用、不需要管理员同意、不碰密码**。

本目录在仓库里是 `0.资料/cuhksz-mail-triage/`。脚本里没有任何个人身份信息：
学号、姓名、邮箱地址都不落盘，登录后 token 只在你本机 DPAPI 加密保存。

## 一、先装依赖并登录

```powershell
$SKILL = "<本目录绝对路径>"          # 例如 C:\Users\你\.dsh\skills\cuhksz-mail-triage
pip install requests                  # 只有一个依赖
python "$SKILL\scripts\mailkit.py" login
```

`login` 会打印一个网址和 8 位码：浏览器打开 <https://microsoft.com/devicelogin> 输入即可。
授权完成后 token 存到 `~/.cuhksz-mail/token.json`（Windows 下为 DPAPI 加密，只有你自己能解）。
之后所有命令都复用它，refresh_token 会自动续期。

验证：

```powershell
python "$SKILL\scripts\mailkit.py" whoami
python "$SKILL\scripts\mailkit.py" folders
```

## 二、整理收件箱

```powershell
python "$SKILL\scripts\triage.py"            # 预览：每封会去哪个桶
python "$SKILL\scripts\triage.py" --apply    # 执行
python "$SKILL\scripts\triage.py" --stats    # 各文件夹现有数量
```

八个桶（顶层文件夹，不存在会自动建）：

`讲座与学术`、`活动与社团`、`校园通知与行政`、`课程与教务`、`就业与实习`、
`图书馆与资源`、`系统与IT通知`、`待定`

**分不掉的邮件留在原地**，不会硬塞进「待定」。看还剩哪些没分：

```powershell
python "$SKILL\scripts\triage.py" --unmatched
```

### 默认处理策略（给助手的指令）

本技能的使用者明确要求：**不要逐封问，按默认判断直接处理**。所以：

1. 分不掉时先看发件人和正文，选最接近的桶；实在拿不准，优先放「校园通知与行政」（行政事务的默认落点），而不是留「待定」。
2. 同一类主题再出现就补一条规则，下次自动命中；规则宁宽勿窄，但**不要加会误伤讲座/招聘的泛词**（例如「邀请」「通知」）。
3. 「待定」不许堆积——每次整理顺手清空；只有真正无法判断的（系统退信、本人误发、纯私人往来）才短期待放。
4. 汇报时只点出**需要本人动手的**：钱、已到或临近的截止日期、必须线下办理的事项。其余一句话带过。

### 加规则

```powershell
python "$SKILL\scripts\triage.py" --add "求职训练营=就业与实习"
python "$SKILL\scripts\triage.py" --add "迎新=活动与社团"
```

规则写在 `scripts/rules.json`，形如 `[["主题片段","桶名"], ...]`，先命中先用。
仓库里已经带了 200 多条按本校邮件攒出来的规则，直接可用。

### 顺手清「已删除邮件」

```powershell
python "$SKILL\scripts\triage.py" --source deleted
python "$SKILL\scripts\triage.py" --source deleted --apply
```

会把删除站里能分类的邮件拉回对应桶（这是真正意义上的"恢复"，不只是整理收件箱）。

## 三、判定顺序（改规则前先看这个）

1. `SUBJECT_OVERRIDES` —— 主题里出现「讲座 / Seminar / 评教 / 业界导师」这类词，**强制**按它走
2. `SENDER_RULES` —— 发件人子串（BlackBoard 的 `bbnoreply@` 只能这样抓：主题只有「课程名: 作业名」）
3. `rules.json` —— 主题片段

为什么顺序是这样：早期把「发件人 → 桶」写成一刀切，结果 `bfmo@` 的**防蛇安全提醒**被归进了
「活动与社团」。发件人只能说明"谁发的"，说不清"这封是干什么的"，所以主题关键词必须能翻盘。

## 四、读写单封邮件

```powershell
python "$SKILL\scripts\mailkit.py" list --top 20 --unread
python "$SKILL\scripts\mailkit.py" list --days 3 --sender library@cuhk.edu.cn
python "$SKILL\scripts\mailkit.py" search "期末考试"
python "$SKILL\scripts\mailkit.py" read <messageId> --chars 3000
python "$SKILL\scripts\mailkit.py" move <messageId> 课程与教务
python "$SKILL\scripts\mailkit.py" mark <messageId> --read
```

## 五、当作 Python 库用

```python
import sys; sys.path.insert(0, r"<SKILL>\scripts")
import mailkit as K
K.get("/me")
K.req("POST", f"/me/messages/{mid}/move", {"destinationId": K.folder_id("讲座与学术")})
```

`K.req()` 已经处理 429/5xx 退避和 401 自动续期，批量动作用 `K.move_many([(mid, fid), ...])`
（内部 `$batch` 每批 20 条）。

## 六、坑（都是踩过的）

- **学校租户限制**：如果设备码页面提示「需要管理员批准」，说明该租户禁了用户自行同意。
  换自己的应用注册（`$env:OAUTH_CLIENT_ID=<你的 client id>`，需在 Azure 里开
  `Mail.ReadWrite` 委托权限）或让 IT 放行。读信一般没问题，**发信**才容易被
  「SMTP AUTH 已禁用」挡住（`535 5.7.139`）。
- **Graph 大面积 502/504 时别怀疑脚本**：先测 `outlook.office.com/mail/` 是否 500。
  学校 Exchange Online 故障过一次，症状是 `/me` 正常、所有 messages 端点超时，
  恢复后旧 access_token 会报 `InvalidAuthenticationToken: Invalid token lifetime`，
  跑一次 `login` 或让 `K.token(force_refresh=True)` 即可。
- **PowerShell 里 `$` 会被展开**：带 `$select`、`$batch` 的代码写成 `.py` 文件再跑，别用 here-string。
- **重定向到文件变 UTF-16**：`python triage.py > out.txt` 在 Windows PowerShell 里是 UTF-16-LE，
  读的时候要 `encoding="utf-16-le"`，或者干脆 `| Tee-Object`。
- 中文输出前设 `$env:PYTHONIOENCODING='utf-8'`，否则交互式管道里会乱码。

## 七、隐私

- 脚本、规则、示例里**没有学号、姓名、邮箱地址**（`rules.json` 只有邮件主题片段和桶名）。
- token 存 `~/.cuhksz-mail/token.json`，Windows 下 DPAPI 加密；`.gitignore` 已排除。
- 别把 `inbox.json` 之类的抓取快照提交进仓库——里面有真实发件人和主题。
