# Second Brain Organizer

一个 Codex Skill，用来把 Apple Notes、Obsidian、浏览器收藏、本机文件、视频收藏、文章收藏、Reminder 和 Calendar 等散乱资料，整理成按使用领域分类、可复检、可复用的个人第二大脑。

## 它解决什么

很多人的资料不是没有价值，而是散在不同地方：

```text
Apple Notes
Obsidian
浏览器收藏
B 站 / YouTube 收藏
微信公众号收藏
本机文档
Downloads
Reminder
Calendar
```

这个 Skill 的目标是帮助你把这些输入整理成：

```text
1. 分类知识
2. 可复用工作流
3. 当前任务和工作重心
```

## 核心原则

按未来怎么用来分类，而不是按资料来自哪里分类。

不要最终整理成：

```text
AppleNotes/
Obsidian/
Bookmarks/
LocalFiles/
```

而是整理成：

```text
20_Areas/Health/
20_Areas/Work/
20_Areas/Finance/
20_Areas/Life/
```

来源可以记录在文档里，但不应该成为最终浏览路径。

## 推荐目录

最小结构：

```text
00_Inbox/
20_Areas/
90_Archive/
```

每个领域：

```text
AreaName/
├── README.md
├── Content/
├── Tasks.md
└── Archive/
```

## 工作流

```text
1. 先定义这个第二大脑最终要解决什么
2. 列出所有资料来源
3. 一次只处理一个来源或一个领域
4. 去掉明显无用内容
5. 去重
6. 按使用领域分类
7. 合并成一个当前最好的答案
8. 给用户人工复检入口
9. 成熟领域沉淀成个人顾问或 skill
10. 最后再对齐 Reminder / Calendar
```

## 安装方式

这个仓库的核心文件是：

```text
SKILL.md
```

把仓库安装或复制到你的 Codex skills 目录后，即可在整理个人知识库时触发使用。

## 适合的触发场景

你可以这样问：

```text
帮我把 Apple Notes 和 Obsidian 整理成第二大脑。
我有浏览器收藏、本机文档和一些笔记，应该怎么分类？
清理这个领域文件夹，告诉我哪些应该合并、归档或移动。
我在工作文件夹里发现了护肤资料，应该怎么处理？
给我一个人工复检清单，确认这个领域是否真的可用。
```

## 重要边界

```text
不要未经确认删除用户文件。
不要把资料来源当成最终目录。
不要为了保留信息，把多个冲突版本都放在活跃区。
不要每发现跨领域资料就打断当前整理。
不要过早导入 Reminder / Calendar 全量任务。
```

## 状态判断

不要直接说“完成”。

使用三种状态：

```text
Codex self-check passed
Waiting for user review
User confirmed
```

只有用户复检确认后，一个领域才算真正完成。
