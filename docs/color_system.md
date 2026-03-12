# 样式系统文档

支持颜色、字体、边框等完整样式控制。

## 支持的颜色格式

### 1. 十六进制颜色

```json
{
  "style": {
    "fillColor": "#FF6B6B"
  }
}
```

- `#RRGGBB` - 标准格式
- `#RGB` - 简写格式（自动扩展）
- `#RRGGBBAA` - 带透明度（自动忽略 alpha）

### 2. 颜色名称

```json
{
  "style": {
    "fillColor": "red",
    "fontColor": "blue"
  }
}
```

支持的颜色名称：
- 基础色：red, green, blue, yellow, cyan, magenta, black, white
- 其他：gray/grey, orange, purple, pink, brown

### 3. RGB/RGBA 格式

```json
{
  "style": {
    "fillColor": "rgb(255, 107, 107)",
    "fontColor": "rgba(0, 0, 0, 0.8)"
  }
}
```

## 样式字段

### 颜色相关

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| `fillColor` | string | 填充背景色 | `"#FF6B6B"` |
| `fontColor` | string | 字体颜色 | `"#333333"` |
| `borderColor` | string | 边框颜色 | `"#CCCCCC"` |

### 字体相关

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| `fontSize` | number/string | 字体大小 (8-72pt) | `14` 或 `"lg"` |
| `fontWeight` | number/string | 字体粗细 | `"bold"` 或 `700` |
| `fontFamily` | string | 字体家族 | `"chinese"` |
| `fontStyle` | string | 字体风格 | `"italic"` |

### 文本相关

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| `textAlign` | string | 文本对齐 | `"center"` |

### 边框相关

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| `borderWidth` | number | 边框宽度 (0-20) | `2` |

## 预设样式模板

使用预设样式快速应用常用配色和字体：

```json
{
  "title": "重要主题",
  "style": "highlight"
}
```

### 可用预设

| 预设名 | 字体大小 | 字体粗细 | 用途 |
|--------|----------|----------|------|
| `default` | 12pt | normal | 默认样式 |
| `highlight` | 16pt | bold | 金色高亮 |
| `warning` | 14pt | bold | 红色警告 |
| `info` | 14pt | normal | 青色信息 |
| `success` | 14pt | normal | 绿色成功 |
| `title` | 24pt | bold | 主标题 |
| `subtitle` | 18pt | bold | 副标题 |
| `emphasis` | 14pt | bold + italic | 强调内容 |

## 预设色板

使用色板快速选择配色方案：

```json
{
  "children": [
    {"title": "节点 1", "style": {"fillColor": "palette:business.primary"}},
    {"title": "节点 2", "style": {"fillColor": "palette:fresh.accent"}}
  ]
}
```

### 可用色板

| 色板名 | 风格 |
|--------|------|
| `business` | 商务专业 |
| `fresh` | 清新自然 |
| `dark` | 深色模式 |
| `basic` | 基础色彩 |

### 色板颜色

**Business:**
- primary: `#2E86AB` (主色)
- secondary: `#A23B72` (次要色)
- accent: `#F18F01` (强调色)

**Fresh:**
- primary: `#7FB069` (主色)
- secondary: `#FFD93D` (次要色)
- accent: `#FF6B6B` (强调色)

**Dark:**
- primary: `#BB86FC` (主色)
- secondary: `#03DAC6` (次要色)
- accent: `#CF6679` (强调色)

## 字体控制

### 字体大小

支持预设名称或直接数字：

```json
{
  "style": {"fontSize": "lg"}    // 16pt
}
```

| 预设名 | 大小 | 用途 |
|--------|------|------|
| `xs` | 10pt | 超小 |
| `sm` | 12pt | 小 |
| `md` | 14pt | 中等 |
| `lg` | 16pt | 大 |
| `xl` | 18pt | 超大 |
| `xxl` | 24pt | 特大 |
| `title` | 28pt | 标题 |
| `heading` | 32pt | 大标题 |

### 字体粗细

支持预设名称或数字 (100-900)：

```json
{
  "style": {"fontWeight": "bold"}  // 或 700
}
```

| 预设名 | 数值 | 说明 |
|--------|------|------|
| `thin` | 100 | 极细 |
| `light` | 300 | 细 |
| `normal` | 400 | 正常 |
| `medium` | 500 | 中等 |
| `bold` | 700 | 粗体 |
| `black` | 900 | 极粗 |

### 字体家族

```json
{
  "style": {"fontFamily": "chinese"}
}
```

| 预设名 | 字体 |
|--------|------|
| `default` | Arial, Helvetica |
| `serif` | Georgia, Times New Roman |
| `sans` | Arial, Helvetica Neue |
| `mono` | Courier New, monospace |
| `chinese` | 微软雅黑，SimHei |

### 字体风格

```json
{
  "style": {"fontStyle": "italic"}
}
```

支持：`normal`, `italic`, `oblique`

### 文本对齐

```json
{
  "style": {"textAlign": "center"}
}
```

支持：`left`, `center`, `right`, `justify`

## 使用示例

### 基础颜色

```json
{
  "title": "项目规划",
  "children": [
    {
      "title": "需求分析",
      "style": {
        "fillColor": "#4ECDC4",
        "fontColor": "#FFFFFF"
      }
    }
  ]
}
```

### 字体控制

```json
{
  "title": "大标题",
  "style": {
    "fontSize": "title",
    "fontWeight": "bold",
    "fillColor": "#2E86AB"
  },
  "children": [
    {
      "title": "重点内容",
      "style": {
        "fontSize": "lg",
        "fontWeight": "bold",
        "fontStyle": "italic"
      }
    },
    {
      "title": "普通内容",
      "style": {"fontSize": "md"}
    }
  ]
}
```

### 完整样式

```json
{
  "title": "完整样式示例",
  "style": {
    "fillColor": "#2E86AB",
    "fontColor": "#FFFFFF",
    "fontSize": "title",
    "fontWeight": "bold",
    "borderWidth": 3
  },
  "children": [
    {
      "title": "斜体强调",
      "style": {
        "fontStyle": "italic",
        "fontWeight": "bold"
      }
    },
    {
      "title": "居中对齐",
      "style": {"textAlign": "center"}
    }
  ]
}
```

### 使用预设样式

```json
{
  "title": "重要通知",
  "style": "highlight",
  "children": [
    {"title": "警告内容", "style": "warning"},
    {"title": "提示信息", "style": "info"}
  ]
}
```

### 使用色板

```json
{
  "title": "商务报告",
  "style": {
    "fillColor": "palette:business.primary",
    "fontColor": "#FFFFFF"
  },
  "children": [
    {
      "title": "主要章节",
      "style": {"fillColor": "palette:business.secondary"}
    },
    {
      "title": "重点内容",
      "style": {"fillColor": "palette:business.accent"}
    }
  ]
}
```

### 自动配色

```python
from app.color_utils import NODE_COLORS

# 为子节点自动分配不同颜色
for i, child in enumerate(children):
    child["style"] = {"fillColor": NODE_COLORS[i % len(NODE_COLORS)]}
```

## API 示例

### 生成带样式的 XMind

```bash
curl -X POST http://localhost:5000/api/generate/xmind \
  -H "Content-Type: application/json" \
  -d '{
    "title": "彩色思维导图",
    "children": [
      {
        "title": "红色节点",
        "style": {"fillColor": "#FF6B6B", "fontColor": "#FFFFFF"}
      },
      {
        "title": "绿色节点",
        "style": {"fillColor": "#98D8C8"}
      },
      {
        "title": "蓝色节点",
        "style": {"fillColor": "#45B7D1", "fontColor": "#FFFFFF"}
      }
    ]
  }'
```

## 工具函数

```python
from app.color_utils import (
    normalize_color,      # 标准化颜色
    hex_to_rgb,           # 十六进制转 RGB
    rgb_to_hex,           # RGB 转十六进制
    lighten_color,        # 调亮颜色
    darken_color,         # 调暗颜色
    get_preset_style,     # 获取预设样式
    get_palette,          # 获取色板
    validate_style        # 验证样式
)

# 示例
color = normalize_color("red")           # -> "#FF0000"
color = normalize_color("rgb(255,0,0)")  # -> "#FF0000"
color = normalize_color("#F00")          # -> "#FF0000"

style = get_preset_style("highlight")    # 获取高亮预设
palette = get_palette("business")        # 获取商务色板
```
