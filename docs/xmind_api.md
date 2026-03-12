# XMind API 文档

支持思维导图的**生成**与**解析**，数据格式统一为树状结构。

## 入参设计

### 基础结构

思维导图采用**树状结构**，每个节点包含：

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `title` | string | ✅ | 节点标题 |
| `children` | array | ❌ | 子节点数组 |
| `note` | string | ❌ | 节点备注 |
| `style` | object | ❌ | 样式配置（预留扩展） |

### 完整入参示例

```json
{
  "title": "项目规划",
  "note": "2024 年度项目总体规划",
  "children": [
    {
      "title": "需求分析",
      "note": "收集并分析用户需求",
      "children": [
        {
          "title": "用户调研"
        },
        {
          "title": "竞品分析"
        }
      ]
    },
    {
      "title": "开发阶段",
      "children": [
        {
          "title": "前端开发",
          "children": [
            {"title": "UI 设计"},
            {"title": "页面开发"},
            {"title": "交互优化"}
          ]
        },
        {
          "title": "后端开发",
          "children": [
            {"title": "API 设计"},
            {"title": "数据库设计"}
          ]
        }
      ]
    },
    {
      "title": "测试上线"
    }
  ]
}
```

## API 接口

### 生成接口

#### 1. 通用生成接口

```
POST /api/generate
Content-Type: application/json

{
  "type": "xmind",
  "output": "my-mindmap.xmind",  // 可选，指定输出文件名
  "content": {
    "title": "中心主题",
    "children": [...]
  }
}
```

### 2. 快捷接口

```
POST /api/generate/xmind
Content-Type: application/json

{
  "title": "中心主题",
  "children": [...]
}
```

### 解析接口

#### 1. 通用解析接口

```
POST /api/parse
Content-Type: multipart/form-data

file: [XMind 文件]
```

响应：
```json
{
  "message": "解析成功",
  "filename": "example.xmind",
  "data": {
    "title": "中心主题",
    "note": "...",
    "children": [...]
  }
}
```

#### 2. 快捷解析接口

```
POST /api/parse/xmind
Content-Type: multipart/form-data

file: [XMind 文件]
```

响应格式与通用接口一致。

### 数据格式说明

**解析输出**与**生成入参**使用相同的树状结构：

```json
{
  "title": "中心主题",
  "note": "备注说明",
  "style": {},
  "children": [
    {
      "title": "子主题",
      "children": [...]
    }
  ]
}
```

这意味着你可以：
1. 解析一个 XMind 文件
2. 修改返回的 JSON 数据
3. 再用修改后的数据生成新的 XMind 文件

实现**解析 → 编辑 → 生成**的完整工作流。

## 样式扩展（预留）

后续将支持自定义样式：

```json
{
  "title": "重要主题",
  "style": {
    "fillColor": "#FFD700",      // 填充颜色
    "fontColor": "#000000",      // 字体颜色
    "fontSize": 14,              // 字体大小
    "borderWidth": 2,            // 边框宽度
    "borderColor": "#FF0000"     // 边框颜色
  },
  "children": [...]
}
```

## Python SDK 使用示例

### 生成思维导图

```python
from app.xmind_generator import generate_xmind, XMindGenerator

# 方式 1: 便捷函数
tree = {
    "title": "我的想法",
    "children": [
        {"title": "子主题 1"},
        {"title": "子主题 2"}
    ]
}
filepath = generate_xmind(tree, output_path="output.xmind")

# 方式 2: 类接口（更灵活）
generator = XMindGenerator()
generator.build_from_tree(tree)
generator.save("output.xmind")
```

### 解析思维导图

```python
from app.xmind_parser import parse_xmind, parse_xmind_to_json

# 方式 1: 解析为字典
tree = parse_xmind("input.xmind")
print(tree["title"])
print(tree["children"])

# 方式 2: 解析为 JSON 字符串
json_str = parse_xmind_to_json("input.xmind")
print(json_str)

# 方式 3: 使用类接口
parser = XMindParser()
tree = parser.parse("input.xmind")
```

### 完整工作流：解析 → 编辑 → 生成

```python
from app.xmind_parser import parse_xmind
from app.xmind_generator import generate_xmind

# 1. 解析现有 XMind 文件
tree = parse_xmind("original.xmind")

# 2. 编辑内容
tree["title"] = "更新后的标题"
tree["children"].append({"title": "新增子主题"})

# 3. 生成新文件
generate_xmind(tree, output_path="updated.xmind")
```

## 设计原则

1. **简洁优先**: 基础用法只需 `title` 和 `children`
2. **渐进增强**: 可选字段不影响基础功能
3. **向后兼容**: 新增字段不破坏现有调用
4. **样式预留**: `style` 字段为后续扩展留好接口
