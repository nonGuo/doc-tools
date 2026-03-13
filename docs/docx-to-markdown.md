# DOCX 转 Markdown 使用指南

## 📋 功能概述

将 Microsoft Word (.docx) 文档转换为 Markdown 格式，支持：

### ✅ 已支持（第二阶段）
- 标题（H1-H6）
- 段落
- 粗体、斜体、粗斜体
- 表格 → Markdown 表格
- 无序列表（项目符号）
- 有序列表（编号）
- 超链接
- 图片提取（可选）

### 🚧 计划支持（第三阶段）
- 自动目录生成
- 样式保留（颜色、字体）
- 批量处理
- 自定义输出模板

---

## 🚀 快速开始

### 方法一：命令行工具

```bash
# 基本用法（输出到控制台）
python test_docx_convert.py document.docx

# 保存到文件
python test_docx_convert.py document.docx output.md
```

### 方法二：Python API

```python
from app.docx_parser import parse_docx, parse_docx_to_file

# 转换为字符串
markdown_content = parse_docx('document.docx')
print(markdown_content)

# 保存到文件
parse_docx_to_file('document.docx', 'output.md')

# 提取图片
parse_docx_to_file('document.docx', 'output.md', extract_images=True)
```

### 方法三：REST API

```bash
# 上传 DOCX 文件，返回 Markdown
curl -X POST http://localhost:5000/api/parse/docx \
  -F "file=@document.docx"
```

**响应示例：**
```json
{
  "message": "解析成功",
  "filename": "document.docx",
  "format": "markdown",
  "content": "# 标题\n\n这是内容..."
}
```

---

## 📝 转换规则

### 标题

| Word | Markdown |
|------|----------|
| 标题 1 / Heading 1 | `# 标题` |
| 标题 2 / Heading 2 | `## 标题` |
| 标题 3 / Heading 3 | `### 标题` |
| ... | ... |

### 文本格式

| Word | Markdown |
|------|----------|
| **粗体** | `**粗体**` |
| *斜体* | `*斜体*` |
| ***粗斜体*** | `***粗斜体***` |

### 列表

**无序列表：**
```markdown
- 项目一
- 项目二
  - 子项目（缩进）
```

**有序列表：**
```markdown
1. 第一步
2. 第二步
3. 第三步
```

### 表格

Word 表格：
| 姓名 | 年龄 | 城市 |
|------|------|------|
| 张三 | 25   | 北京 |
| 李四 | 30   | 上海 |

转换为 Markdown 表格：
```markdown
| 姓名 | 年龄 | 城市 |
|------|------|------|
| 张三 | 25   | 北京 |
| 李四 | 30   | 上海 |
```

### 图片

提取图片时，会保存到 `images/` 目录：
```markdown
![图片](images/image_1.png)
```

---

## 🔧 高级选项

### 图片提取

```python
from app.docx_parser import DocxParser

# 自定义图片保存目录
parser = DocxParser(
    'document.docx',
    extract_images=True,
    images_dir='./my_images'
)
markdown = parser.parse()
```

### 批量转换

```python
import os
from app.docx_parser import parse_docx_to_file

docx_files = ['doc1.docx', 'doc2.docx', 'doc3.docx']

for docx_file in docx_files:
    output_file = docx_file.replace('.docx', '.md')
    parse_docx_to_file(docx_file, output_file)
    print(f"✅ {docx_file} → {output_file}")
```

---

## ⚠️ 注意事项

1. **复杂格式**：某些复杂格式（如文本框、艺术字）可能无法完美转换
2. **宏和脚本**：VBA 宏不会被转换
3. **修订模式**：修订标记会被忽略
4. **图片格式**：支持常见图片格式（PNG、JPG、GIF 等）
5. **编码**：输出文件使用 UTF-8 编码

---

## 🐛 常见问题

### Q: 表格转换后格式错乱？
A: 确保 Word 表格是标准表格，避免使用嵌套表格或合并单元格。

### Q: 列表没有正确识别？
A: 使用 Word 的内置列表样式（List Bullet / List Number），避免手动输入项目符号。

### Q: 图片没有提取？
A: 确保设置 `extract_images=True`，并检查输出目录是否有写入权限。

### Q: 超链接丢失？
A: 确保超链接是通过 Word 的"插入超链接"功能添加的，而非纯文本 URL。

---

## 📚 示例

### 示例 1：简单文档

```python
from app.docx_parser import parse_docx

docx_content = """
# 项目报告

## 概述

这是一个**重要**的项目报告。

## 任务列表

1. 需求分析
2. 设计
3. 开发
4. 测试

## 团队成员

| 姓名 | 角色 |
|------|------|
| 张三 | 项目经理 |
| 李四 | 开发负责人 |
"""

# 转换
markdown = parse_docx('report.docx')
print(markdown)
```

### 示例 2：带图片的文档

```python
from app.docx_parser import parse_docx_to_file

# 提取图片
output = parse_docx_to_file(
    'document.docx',
    'output.md',
    extract_images=True
)

print(f"转换完成：{output}")
print("图片保存在：images/")
```

---

## 🔗 相关资源

- [Python-docx 文档](https://python-docx.readthedocs.io/)
- [Markdown 语法指南](https://commonmark.org/help/)
- [项目 GitHub](https://github.com/your-repo/doc-tools)

---

## 📞 反馈与支持

如有问题或建议，请提交 Issue 或联系开发团队。
