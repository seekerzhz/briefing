# Briefing UI Design System
## iOS-Style Editorial Redesign

---

## 1. 设计原则

### 核心定位
Briefing 不是"英语学习网站"。Briefing 是"每天一封精致阅读邮件"。

### 设计关键词
- **Flat** — 零阴影、零渐变、零圆角卡片
- **Editorial** — 报纸/杂志的排版逻辑
- **Calm** — 不打扰、不催促、不闪烁
- **Reader First** — 内容为王，UI 退后

### 禁止清单
- ❌ 阴影 (box-shadow)
- ❌ 渐变背景
- ❌ 彩色卡片 / 色块
- ❌ 圆角大于 4px
- ❌ 动画（除必要过渡外）
- ❌ 悬浮按钮 (FAB)
- ❌ 标签页/选项卡 (Tabs)

---

## 2. 色彩系统

### 背景色
| Token | Hex | 用途 |
|-------|-----|------|
| `bg-primary` | `#FAFAF8` | 主背景（暖白，不是纯白） |
| `bg-secondary` | `#F5F5F3` | 次级背景、翻译区块 |
| `bg-tertiary` | `#EEEEEC` | 悬停状态、分隔 |

### 文字色
| Token | Hex | 用途 |
|-------|-----|------|
| `text-primary` | `#1C1C1E` | 主标题、正文 |
| `text-secondary` | `#3A3A3C` | 副标题、翻译文字 |
| `text-tertiary` | `#8E8E93` | 元数据、时间、标签 |
| `text-quaternary` | `#C7C7CC` | 禁用、占位符 |

### 强调色（极度克制）
| Token | Hex | 用途 |
|-------|-----|------|
| `accent` | `#007AFF` | 链接、Topic 标签、交互高亮 |
| `accent-secondary` | `#5856D6` | 次级按钮 |

### 分隔线
| Token | Hex | 用途 |
|-------|-----|------|
| `separator` | `#E5E5EA` | 普通分隔线（0.5px） |
| `separator-strong` | `#C6C6C8` | 强分隔线（1px） |

---

## 3. 字体系统

### 核心规则
- **标题/展示文字** → Serif（衬线体）→ 权威感、编辑感
- **正文/界面文字** → Sans-serif（无衬线）→ 清晰度、可读性
- **音标/代码** → Monospace

### 字体栈

#### Serif（标题）
```css
font-family: 'New York', 'Source Han Serif SC', 'Noto Serif CJK SC', 'Songti SC', serif;
```

#### Sans-serif（正文）
```css
font-family: 'SF Pro Text', -apple-system, 'MiSans', 'HarmonyOS Sans', 'PingFang SC', 'Microsoft YaHei', sans-serif;
```

#### Display（品牌）
```css
font-family: 'SF Pro Display', -apple-system, 'MiSans', sans-serif;
```

#### Monospace
```css
font-family: 'SF Mono', 'Menlo', 'Courier New', monospace;
```

### 字号层级（iOS Dynamic Type）

| Token | Size | Line Height | Weight | Tracking | 用途 |
|-------|------|-------------|--------|----------|------|
| `large-title` | 34px | 1.2 | 600 | -0.022em | 文章大标题 |
| `title-1` | 28px | 1.25 | 600 | -0.021em | 页面标题 |
| `title-2` | 22px | 1.3 | 600 | -0.019em | 区块标题 |
| `title-3` | 20px | 1.3 | 500 | -0.019em | 卡片标题 |
| `body` | 17px | 1.6 | 400 | -0.019em | 正文阅读 |
| `callout` | 16px | 1.5 | 400 | -0.02em | 强调正文 |
| `subhead` | 15px | 1.4 | 400 | -0.016em | 小标题 |
| `footnote` | 13px | 1.4 | 400 | 0 | 元数据、时间 |
| `caption` | 12px | 1.3 | 400 | 0 | 标签、徽章 |

### 字重
- 400 Regular — 正文
- 500 Medium — 小标题
- 600 Semibold — 标题、标签
- 700 Bold — 极少使用

---

## 4. 间距系统

### 页面边距
| 断点 | 水平边距 |
|------|----------|
| Mobile (< 640px) | 24px |
| Tablet (640-1024px) | 48px |
| Desktop (> 1024px) | 64px |

### 垂直节奏
| Token | 值 | 用途 |
|-------|-----|------|
| `space-xs` | 8px | 紧凑间距 |
| `space-sm` | 16px | 元素内边距 |
| `space-md` | 24px | 区块间距 |
| `space-lg` | 40px | 大区块分隔 |
| `space-xl` | 64px | 页面级分隔 |

### 内容最大宽度
| 元素 | 最大宽度 |
|------|----------|
| 阅读正文 | 680px |
| 整体页面 | 960px |
| 邮件内容 | 680px |

---

## 5. 组件规范

### 5.1 按钮

**主按钮**
```
背景: #1C1C1E
文字: #FAFAF8
字体: SF Pro Text, 15px, 500
内边距: 12px 24px
圆角: 0px (直角)
悬停: 背景 #3A3A3C
```

**次按钮**
```
背景: transparent
边框: 1px solid #1C1C1E
文字: #1C1C1E
字体: SF Pro Text, 15px, 500
内边距: 12px 24px
圆角: 0px
悬停: 背景 rgba(0,0,0,0.04)
```

**图标按钮**
```
尺寸: 38px × 38px
边框: 1px solid #E5E5EA
背景: transparent
圆角: 0px
悬停: 背景 #F5F5F3
```

### 5.2 输入框

```
背景: #FFFFFF
边框: 1px solid #E5E5EA
文字: #1C1C1E
字体: SF Pro Text, 15px
内边距: 12px 16px
圆角: 0px
聚焦: 边框 #1C1C1E
占位符: #C7C7CC
```

### 5.3 卡片（极少使用）

```
背景: #F5F5F3
边框: 无
阴影: 无
圆角: 0px
内边距: 24px
```

### 5.4 分隔线

```
颜色: #E5E5EA
高度: 0.5px (hairline)
```

### 5.5 Topic 标签

```
字体: SF Pro Display, 12px, 600
颜色: #007AFF
字间距: 0.08em
文字转换: uppercase
背景: 无
边框: 无
```

### 5.6 难度徽章

```
字体: SF Pro Text, 11px, 600
颜色: #3A3A3C
背景: #F5F5F3
内边距: 2px 8px
圆角: 4px (唯一允许的小圆角)
```

---

## 6. 页面布局

### 6.1 邮件模板 (email.html.j2)

```
[Masthead]
  Briefing (Serif, 24px, centered)
  June 05, 2026 · Issue #001 (Sans, 13px, tertiary)

[Hairline Separator]

[Article Header]
  TOPIC BADGE (Sans, 12px, accent, uppercase)
  Article Title (Serif, 32-40px, primary)
  Subtitle (Serif, 20px, secondary, italic)
  Meta: B2 · 218 words · 5 min read (Sans, 13px, tertiary)

[Hairline Separator]

[Original Section]
  ORIGINAL (Sans, 11px, tertiary, uppercase label)
  Article Body (Serif, 18px, 1.7 line-height)
  → 首字下沉 (drop cap)

[Hairline Separator]

[Translation Section]
  背景: #F5F5F3 (全宽出血)
  TRANSLATION (Sans, 11px, tertiary, uppercase label)
  Translation Body (Sans, 16px, 1.8 line-height, secondary color)

[Hairline Separator]

[Analysis Section]
  SENTENCE ANALYSIS (Sans, 11px, tertiary, uppercase label)
  
  [Sentence Card]
    Sentence 一 (Sans, 13px, tertiary)
    Original (Serif, 17px, left border accent)
    Translation (Sans, 15px, secondary)
    
    VOCABULARY (Sans, 11px, tertiary label)
    word /phonetic/ meaning (Sans, 14px)
    
    STRUCTURE (Sans, 11px, tertiary label)
    explanation (Sans, 14px)
    
    EXPLANATION (Sans, 11px, tertiary label)
    explanation (Sans, 14px)
  
  [Hairline Separator between cards]

[Footer]
  Owl Icon (32px, muted)
  Briefing (Serif, 18px)
  Daily English Reading, Refined. (Sans, 13px, tertiary)
  Archive · Subscribe · Unsubscribe (Sans, 12px, accent links)
```

### 6.2 PDF 模板 (article.tex.j2)

```
[Header]
  BRIEFING (left) · ISSUE #001 (right)
  
[Article Header]
  TOPIC (Sans, 9px, accent, uppercase)
  Title (Serif, 28px, bold)
  Subtitle (Serif, 15px, italic, secondary)
  Meta: B2 · 218 WORDS · 5 MIN READ (Sans, 9px, tertiary)

[Hairline]

[Original]
  ORIGINAL (Sans, 8px, tertiary, uppercase label)
  Body (Serif, 11px, 1.5 line-height)

[Hairline]

[Translation]
  TRANSLATION (Sans, 8px, tertiary, uppercase label)
  Body (Sans, 10px, 1.6 line-height, secondary)

[Hairline]

[Analysis]
  SENTENCE ANALYSIS (Sans, 8px, tertiary, uppercase label)
  
  [Sentence Card]
    SENTENCE 一 (Sans, 9px, tertiary)
    Original (Serif, 11px, indented)
    Translation (Sans, 10px, secondary)
    VOCABULARY / STRUCTURE / EXPLANATION (Sans, 8px, tertiary label)
    Content (Sans, 9px)
    
    [Hairline between cards]

[Footer]
  Briefing (Sans, 14px, bold)
  Daily English Reading, Refined. (Sans, 9px, tertiary)
```

### 6.3 前端网站

#### 首页
```
[Header]
  Briefing (Serif, 18px, bold) + Search Icon + Archive Icon

[Main Content - 2 Column on Desktop]
  Left (wider):
    Today's Article
      Date · Category (Sans, 13px, tertiary)
      Title (Serif, 48-60px, bold, tight leading)
      Angle (Serif, 20px, italic, secondary)
      
      [Reading Area]
        Article Body (Serif, 19px, 1.75 line-height)
        
      [Translation Panel]
        全文翻译 (Sans, 16px, 1.8 line-height, secondary)
        
      [Analysis Panel]
        逐句解析 (卡片式，同邮件)
  
  Right (sidebar):
    Subscribe
      Email input + Submit button
    
    Recent 7 Days
      [Article List]
        Date · Category (Sans, 12px, tertiary)
        Title (Serif, 20px)
        Excerpt (Sans, 14px, secondary)
        
[Footer]
  Briefing Observer · Minimal daily English reading
```

#### 文章页
```
同首页，但聚焦单篇文章
增加: 上一篇 / 下一篇 导航
增加: 难度标识、阅读时间
```

#### 归档页
```
[Header]
[Year/Month Filter]
[Article Grid - single column]
  Date
  Title (Serif, 24px)
  Excerpt (Sans, 14px)
  Category Badge
[Footer]
```

---

## 7. 邮件客户端兼容性

### 安全 CSS 属性
- `font-family` — 使用系统字体栈
- `font-size`, `line-height`, `color`
- `text-align`, `text-decoration`
- `margin`, `padding`
- `border` (简单边框)
- `background-color`
- `max-width`, `width`

### 避免使用
- Flexbox / Grid（部分客户端不支持）
- CSS 变量
- `calc()`
- 伪元素 (`::before`, `::after`)
- 外部字体加载（使用系统字体）

### 邮件模板策略
- 使用表格布局作为 fallback
- 内联所有 CSS
- 提供纯文本版本
- 测试：Apple Mail, Gmail, Outlook, iOS Mail

---

## 8. 响应式断点

| 名称 | 宽度 | 调整 |
|------|------|------|
| Mobile | < 640px | 单栏，减小边距，标题缩小 |
| Tablet | 640-1024px | 双栏，中等边距 |
| Desktop | > 1024px | 最大内容宽度，大边距 |

### 关键调整
- 标题: 40px → 32px → 28px
- 边距: 64px → 48px → 24px
- 侧边栏: 显示 → 折叠到底部
- 分析卡片: 双栏 → 单栏

---

## 9. 品牌元素

### Owl 图标
- 风格: 极简线条，单线勾勒
- 颜色: `#1C1C1E` (主) / `#8E8E93` (muted)
- 尺寸: 邮件 32px, 网站 24-32px, PDF 小尺寸
- 禁止: 彩色、卡通、渐变填充

### 品牌文字
- "Briefing" — Serif, Semibold
- "Observer" — 可选副标
- 标语: "Daily English Reading, Refined."

---

## 10. 实施优先级

### Phase 1: 邮件模板 (最高优先级)
- [ ] 重写 email.html.j2
- [ ] 实现 iOS 字体栈
- [ ] 实现 serif/sans 分离
- [ ] 测试邮件客户端兼容性

### Phase 2: PDF 模板
- [ ] 重写 article.tex.j2
- [ ] 配置 XeLaTeX 字体
- [ ] 实现 iOS 色彩
- [ ] 测试中文渲染

### Phase 3: 前端网站
- [ ] 更新 tailwind.config.ts
- [ ] 重写 main.tsx 组件
- [ ] 实现响应式布局
- [ ] 添加字体加载策略

### Phase 4: 品牌资产
- [ ] 优化 owl.svg
- [ ] 创建 favicon
- [ ] 创建社交媒体卡片

---

## 附录: 字体安装

### macOS
- New York: 系统自带 (macOS 10.15+)
- SF Pro: 系统自带
- PingFang SC: 系统自带

### Windows
- MiSans: 需安装 (小米字体，免费商用)
- HarmonyOS Sans: 需安装 (华为字体，免费商用)
- Source Han Serif SC: 需安装 (Adobe 开源)

### Linux
- Noto Serif CJK SC: `fonts-noto-cjk`
- Noto Sans CJK SC: `fonts-noto-cjk`

### LaTeX (XeLaTeX)
```bash
# 安装字体到系统后，XeLaTeX 自动识别
# 或放入项目 fonts/ 目录，使用 Path 指定
```
