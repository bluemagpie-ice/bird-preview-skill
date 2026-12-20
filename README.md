# 观鸟预习

`bird-watching-preview` 是一个 Codex Skill。它将中国观鸟记录中心导出的地点鸟种表与个人已观记录匹配，生成可筛选的 Excel 清单或按分类编排的 Word 预习稿。支持单个地点，也可合并多个景区或月份的数据。

## 安装

### 让 Codex 安装

在 Codex 对话中复制并发送这段提示语。

```text
帮我安装 https://github.com/bluemagpie-ice/bird-preview-skill 仓库里的 bird-watching-preview Skill。Skill 位于仓库根目录，请完整安装到我的 Codex 用户技能目录。
```

### 手动安装

安装时保留整个 Skill 目录，工作流、保护名录和抽页脚本都通过相对路径引用。

在 PowerShell 中运行以下命令，将 Skill 安装到当前用户的 Codex 技能目录。

```powershell
$skillDir = Join-Path $HOME '.agents/skills/bird-watching-preview'
git clone https://github.com/bluemagpie-ice/bird-preview-skill.git $skillDir
```

只想在某个项目使用时，可从项目根目录克隆到 `.agents/skills/bird-watching-preview`。如果技能未出现在选择列表中，重启 Codex。参见 [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)。

## 第一次使用

准备地点鸟种 Excel 导出表，以及用于匹配的个人已观记录。一次预习涉及多个景区或月份时，可以提供包含多份 Excel 的目录，并附上各「地点 × 时段」的报告总数。报告总数可用于计算记录率。缺少报告总数时仍可合并清单，跨地点比较会跳过。

在 Codex 对话中输入，按实际情况替换路径。

> 使用 $bird-watching-preview 生成观鸟预习资料。地点鸟种数据在 `D:\观鸟\目标鸟种.xlsx`，个人已观记录在 `D:\观鸟\已观记录.xlsx`。我想先看 Excel，再决定是否补充 Word。

没有个人已观记录时，可以明确告诉 Codex 本次按全部未见处理。默认输出目录是输入表所在目录下的 `生成文件`，输入为文件夹时则是该文件夹下的 `生成文件`。Codex 会展示完整路径，请你确认或指定其他位置。

## 输出

| 格式 | 文件 | 内容 |
| --- | --- | --- |
| Excel | `鸟种预习清单.xlsx` | 全部鸟种及单独的预习清单，可按已观状态、优先级和保护等级筛选。 |
| Word | `<目标地区> 预习记录.docx` | 收录全部未见鸟和已见的国家一级保护鸟，提供外观、易混淆区别及适用类群的鸣声提示。 |

可选择只生成 Excel、只生成 Word、同时生成两种格式，或先看 Excel 再决定。进入 Word 阶段后，Codex 会询问是否有旧预习稿或其他参考。旧参考和新 Word 稿默认长期保存，首次保存时会确认个人资料目录。如果只希望本次使用，可以直接说明。

## 仓库文件

- [SKILL.md](SKILL.md) 定义技能入口、交互步骤和交付规则。
- [工作流](references/workflow.md) 说明鸟种匹配、记录率和表格输出规则。
- [Word 预习规范](references/word-preview.md) 与 [抽页脚本](scripts/sample_word_pages.py) 用于编排和抽查 Word 稿。
- [国家重点保护鸟类名录](references/china-protected-birds.csv) 提供保护等级和异名匹配数据。
- [个人记忆规则](references/personal-memory.md) 说明参考资料、已观记录和学习偏好的保存与复用。
