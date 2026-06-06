# Briefing PDF 模板设计

## 整体结构

```
[Header 页眉]
[Hairline 分隔线]
[Article Header 文章头]
[Hairline 分隔线]
[Original Section 原文区]
[Hairline 分隔线]
[Translation Section 翻译区]
[Hairline 分隔线]
[Analysis Section 解析区]
[Footer 页脚]
```

---

## 页面设置

| 参数 | 值 | 说明 |
|------|-----|------|
| 纸张 | A4 | 标准 |
| 页边距-上 | 20mm | 紧凑 |
| 页边距-下 | 28mm | 稍宽，给页脚留空间 |
| 页边距-左 | 24mm | 标准 |
| 页边距-右 | 24mm | 标准 |

**为什么上边距比下边距小？**

人的视觉重心偏上。上边距小让内容更靠近视线中心，下边距大给页脚呼吸空间。

---

## 1. Header 页眉

```
BRIEFING                          ISSUE #001
────────────────────────────────────────────
```

**设计要点：**
- 左对齐：BRIEFING（Sans, 9px, 灰色, 大写）
- 右对齐：ISSUE #001（Sans, 9px, 灰色, 大写）
- 底部 hairline 分隔线
- 每页重复出现

---

## 2. Article Header 文章头

```
TECHNOLOGY                              ← Sans, 9px, 蓝色, 大写

When a Small Tool Changes               ← Serif, 28px, Semibold
a Classroom                               ← 标题换行保持左对齐

技术进入课堂时应服务注意力             ← Serif, 15px, 斜体, 灰色
而非取代思考

B2 · 232 WORDS · 5 MIN READ            ← Sans, 9px, 灰色
```

**设计要点：**
- Topic：蓝色 (#007AFF)，微型大写
- 标题：Serif，28px（比邮件小，因为纸张物理尺寸限制）
- 副标题：Serif，斜体，灰色
- 元数据：大写，微型，灰色
- 标题与正文之间留白 2em

---

## 3. Original Section 原文区

```
ORIGINAL                                ← Sans, 8px, 灰色, 大写

On a cloudy morning in June, a teacher  ← Serif, 11px, 行高 1.5
asked her students to look at a new
rule on the classroom wall. It said
that every group must leave one chair
empty during discussion.

The teacher did not explain it
immediately. She asked them to begin
their work and notice what happened.
```

**设计要点：**
- 标签："ORIGINAL"，8px，大写（比邮件更小，纸张上微型文字有精致感）
- 正文：Serif，11px，行高 1.5
- 段落间距：0.8em
- 无首字下沉（PDF 上首字下沉容易显得廉价）

---

## 4. Translation Section 翻译区

```
────────────────────────────────────────────  ← hairline

TRANSLATION                             ← Sans, 8px, 灰色, 大写

六月一个多云的早晨，一位老师让学生   ← Sans, 10px, 行高 1.6, 灰色
看教室墙上的一条新规则。每个小组讨论
时，都必须留出一把空椅子。
```

**设计要点：**
- 顶部 hairline 分隔
- 标签："TRANSLATION"，8px，大写
- 正文：Sans，10px，灰色 (#3A3A3C)
- 行高 1.6（比英文略宽松，中文需要）

---

## 5. Analysis Section 解析区

```
────────────────────────────────────────────  ← hairline

SENTENCE ANALYSIS                       ← Sans, 8px, 灰色, 大写

SENTENCE 一                             ← Sans, 9px, 灰色

  On a cloudy morning in June, a        ← Serif, 11px, 缩进
  teacher asked her students...

六月一个多云的早晨...                   ← Sans, 10px, 灰色

VOCABULARY                              ← Sans, 8px, 灰色, 大写
cloudy /ˈklaʊdi/ 多云的                 ← Sans, 9px
rule /ruːl/ 规则                        ← Sans, 9px

STRUCTURE                               ← Sans, 8px, 灰色, 大写
先找主干，再看时间状语...               ← Sans, 9px

EXPLANATION                             ← Sans, 8px, 灰色, 大写
这一句的阅读重点是...                   ← Sans, 9px

────────────────────────────────────────────  ← hairline

SENTENCE 二
...
```

**设计要点：**
- 每个句子之间 hairline 分隔
- 句子编号："SENTENCE 一"，9px，灰色
- 原句：Serif，11px，左侧缩进 1em（不用边框，纸张上边框太粗）
- 手译：Sans，10px，灰色
- 标签：8px，大写，灰色
- 内容：9px，紧凑（PDF 上信息密度可以更高）

---

## 6. Footer 页脚

```



────────────────────────────────────────────  ← hairline（占 30% 宽度，居中）

              Briefing                   ← Sans, 14px, Semibold, 居中

      Daily English Reading, Refined.    ← Sans, 9px, 灰色, 居中

         briefing.example.com            ← Sans, 8px, 灰色, 居中
```

**设计要点：**
- 顶部 hairline 只占 30% 宽度，居中（精致感）
- 品牌名：Sans，14px（PDF 上不用 Serif，避免与标题竞争）
- 标语：9px，灰色
- 网址：8px，灰色

---

## 字体配置

### 英文字体
- **Serif**：Times New Roman（系统自带，PDF 兼容最好）
- **Sans**：Helvetica Neue（系统自带）

### 中文字体
- **Serif**：Source Han Serif SC（思源宋体，开源）
- **Sans**：MiSans（小米字体，免费商用）

### 备用字体
- Noto Serif CJK SC
- Noto Sans CJK SC
- SimSun（Windows 兜底）

---

## 色彩（PDF 专用）

PDF 使用 CMYK 或 RGB 定义：

| Token | RGB | 用途 |
|-------|-----|------|
| text-primary | #1C1C1E | 主文字 |
| text-secondary | #3A3A3C | 次级文字 |
| text-tertiary | #8E8E93 | 元数据 |
| accent | #007AFF | Topic 标签 |
| separator | #E5E5EA | 分隔线 |
| bg-primary | #FAFAF8 | 页面背景 |

---

## 与邮件模板的差异

| 元素 | 邮件 | PDF | 原因 |
|------|------|-----|------|
| 标题字号 | 32-40px | 28px | 纸张物理尺寸限制 |
| 正文字号 | 18px | 11px | 纸张信息密度更高 |
| 标签字号 | 11px | 8px | 纸张上微型文字精致 |
| 首字下沉 | 有 | 无 | 纸张上容易显廉价 |
| 原句边框 | 2px 左边框 | 1em 缩进 | 纸张上边框太粗 |
| 翻译背景 | #F5F5F3 全宽 | 无背景，hairline 分隔 | PDF 不支持出血 |
| 页脚品牌 | Serif | Sans | 避免与标题竞争 |
| 链接 | 蓝色可点击 | 灰色不可点击 | PDF 链接需单独处理 |

---

## 页眉页脚设置

- 页眉：每页重复，BRIEFING | ISSUE #001
- 页脚：页码居中，9px，灰色
- 首页：可隐藏页眉页脚，让标题更突出
