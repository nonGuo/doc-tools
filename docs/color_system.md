# 颜色系统文档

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

| 字段 | 类型 | 说明 | 示例 |
|------|------|------|------|
| `fillColor` | string | 填充背景色 | `"#FF6B6B"` |
| `fontColor` | string | 字体颜色 | `"#333333"` |
| `fontSize` | number | 字体大小 (8-72) | `14` |
| `borderColor` | string | 边框颜色 | `"#CCCCCC"` |
| `borderWidth` | number | 边框宽度 (0-20) | `2` |

## 预设样式模板

使用预设样式快速应用常用配色：

```json
{
  "title": "重要主题",
  "style": "highlight"
}
```

### 可用预设

| 预设名 | 效果 | 用途 |
|--------|------|------|
| `default` | 白底黑字 | 默认样式 |
| `highlight` | 金色高亮 | 重点内容 |
| `warning` | 红色警告 | 警告/错误 |
| `info` | 青色信息 | 提示信息 |
| `success` | 绿色成功 | 成功状态 |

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

## 使用示例

### 基础用法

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
    },
    {
      "title": "开发阶段",
      "style": {
        "fillColor": "#FF6B6B",
        "fontColor": "#FFFFFF",
        "borderWidth": 2
      }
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
