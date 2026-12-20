# Skill

可复用的 AI agent 技能（DSH skill），每个子目录一个技能，互相独立。

| 技能 | 做什么 | 形态 |
| --- | --- | --- |
| [cuhksz-mail-triage](cuhksz-mail-triage/) | 学校 Outlook 收件箱按八个桶自动归类（Graph + 设备码登录，无需 Azure 注册） | **仓库内置**，含 200+ 条规则 |
| [bb-download](bb-download/) | Blackboard 一门课的全量归档：遍历内容区、md5 去重、解包 zip、生成索引、与线上逐字节核对 | **指向上游**（第三方项目，见该目录说明） |
| [ppt-to-interactive-deck](ppt-to-interactive-deck/) | 英文 PPT/PDF 课件逐页翻译成中文，生成单文件交互 HTML 课件（SVG 重绘 + 动画 + Tab/翻页/进度条） | **仓库内置**，含提取脚本、模板与成品参考图 |

## 怎么装到本机

技能目录放到 `~/.dsh/skills/` 下就会被 DSH 自动发现（重启或新开会话生效）：

```powershell
$SKILLS = "$env:USERPROFILE\.dsh\skills"
New-Item -ItemType Directory -Force $SKILLS | Out-Null

# 仓库内置的，直接复制
Copy-Item "<本仓库>\其他资料\Skill\cuhksz-mail-triage" $SKILLS -Recurse -Force
Copy-Item "<本仓库>\其他资料\Skill\ppt-to-interactive-deck" $SKILLS -Recurse -Force

# 指向上游的，按各自 README 里的命令安装
```

装完在这个目录（或任意工作区）说「整理邮件」「把课程资料抓下来」「把这份 PPT 转成中文交互网页」就会自动命中对应技能。

## 一个技能目录长什么样

```
<skill-name>/
  SKILL.md          # 必须有：YAML frontmatter（name + description，description 决定何时被触发）+ 使用说明
  README.md         # 给人看的快速上手（可选，但建议有）
  scripts/          # 实际干活的脚本
  .gitignore        # 凭据、抓取快照、__pycache__ 全部排除
```

`SKILL.md` 的 `description` 是唯一的触发依据，所以要写清**什么场景该加载它**（把用户可能说的原话、中英文说法都列进去），而不只是写它是什么。

## 约定

- **不提交凭据和个人信息**：token、cookie、学号、姓名、邮箱地址一律不进仓库，`.gitignore` 兜底。
- **不提交抓取快照**：`inbox.json`、`plan.json`、`_bb_sync/` 这类中间产物含真实数据，只保留脚本与规则。
- 第三方项目**优先指向上游**，不复制代码；确需内置时保留原 LICENSE 并注明来源与版本。
