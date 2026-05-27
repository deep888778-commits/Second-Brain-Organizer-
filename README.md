# Second Brain Organizer

把 Apple Notes、Obsidian、浏览器收藏、本机文档、视频收藏、文章收藏和任务清单，整理成一个按使用领域分类、可复检、可复用的个人第二大脑。

核心目标只有三个：

```text
1. 保存分类知识
2. 沉淀重复工作流
3. 梳理当前工作重心
```

## 适合谁

适合资料很多但已经失控的人：

```text
Apple Notes 里有想法
Obsidian 里有旧知识库
浏览器和视频收藏里有大量待看资料
本机文件夹里有项目、截图、文档
Reminder / Calendar 里有执行任务
```

这个 skill 不追求一次性导入所有东西。它先帮你建立稳定分类，再逐个来源整理。

## 核心原则

最终按“未来怎么用”分类，不按“资料来自哪里”分类。

不要把最终结果整理成：

```text
AppleNotes/
Obsidian/
Bookmarks/
LocalFiles/
```

应该整理成：

```text
20_Areas/
├── Health/
├── Work/
├── Finance/
├── Life/
└── ...
```

来源可以记录在文档里，但不应该成为最终浏览路径。

## 推荐结构

最小顶层结构：

```text
00_Inbox/
20_Areas/
90_Archive/
```

每个领域建议保持简单：

```text
AreaName/
├── README.md
├── Content/
├── Tasks.md
└── Archive/
```

## 快速开始

### 1. 安装或复制 skill

把本仓库放到你的 Codex skills 目录，或用支持 GitHub repo 的 skill 安装方式安装。

仓库的核心文件是：

```text
SKILL.md
```

### 2. 先盘点资料来源

如果还没有目录，可以先创建一个最小工作区：

```bash
python3 scripts/init_workspace.py ~/SecondBrain --area Personal --area Work --area Finance --area Life
```

可以先用脚本扫描本机文件夹：

```bash
python3 scripts/scan_sources.py ~/Documents ~/Downloads --max-depth 2 --limit 80 > source-inventory.md
```

脚本只读目录，不移动、不删除文件。

### 3. 让 Codex 开始整理

示例提示词：

```text
Use $second-brain-organizer to help me organize Apple Notes and Obsidian into a domain-based second brain.
```

或中文：

```text
使用 $second-brain-organizer，帮我把 Apple Notes、Obsidian 和本机文档整理成按领域使用的第二大脑。
```

## 工作流

```text
1. 定义第二大脑最终用途
2. 列出所有资料来源
3. 先做来源盘点，不急着导入
4. 一次只处理一个来源或一个领域
5. 删除明显无用内容
6. 按正文去重
7. 按使用领域分类
8. 合并成一个当前最好的答案
9. 给用户人工复检入口
10. 稳定领域再沉淀成顾问、skill 或任务提醒
```

## 仓库结构

```text
SKILL.md
README.md
agents/openai.yaml
references/
  workflow.md
  classification-principles.md
templates/
  source-inventory.md
  area-review.md
  area-readme.md
  tasks.md
examples/
  apple-notes-obsidian-local-files.md
scripts/
  init_workspace.py
  scan_sources.py
```

## 能做到什么

```text
能做：创建基础目录、扫描本机文件、给分类建议、去重、合并当前最佳答案、生成复检入口
不能自动保证：外部 App 导出、私人账号授权、用户价值判断、未经确认的删除
```

## 什么时候算整理好

不要直接说“完成”。使用三种状态：

```text
Codex 自检通过
等待用户复检
用户确认通过
```

每次交付都应该说明：

```text
自检做了什么
用户应该检查哪个文件或目录
用户应该按哪些问题检查
```

## 重要边界

```text
不要未经确认删除用户文件
不要把资料来源当成最终目录
不要把多个冲突版本都放在活跃区
不要因为跨领域资料打断当前领域
不要过早导入 Reminder / Calendar 全量任务
```

Reminder 和 Calendar 应该在知识结构稳定后再接入。文档负责判断和上下文，Reminder 负责执行动作，Calendar 负责固定时间事件。
