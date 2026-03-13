# 📄 DOC-Tools - 文档转换工具

**版本：** v0.3.0  
**状态：** ✅ 生产就绪  
**测试：** ✅ 33/33 通过 (100%)

一个强大的文档转换工具，支持 DOCX、XMind 等格式转换为 Markdown，保持文档结构完整性。

---

## ✨ 核心特性

### 🎯 结构完整性保证
- ✅ **表格不会移动到其他章节** - 按文档 XML 顺序遍历，保持原始位置
- ✅ 段落顺序完全保留
- ✅ 列表位置正确
- ✅ 内容无丢失

### 📋 完整功能
- ✅ **第一阶段** - 标题、段落、粗体、斜体
- ✅ **第二阶段** - 表格、列表、图片、超链接
- ✅ **第三阶段** - 自动目录、批量处理、模板系统

### 🚀 高效便捷
- 批量转换整个目录
- 自动生成目录（TOC）
- 5 种预定义模板
- 命令行 + API 双支持

---

## 🚀 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 基本使用

```bash
# 单个文件转换
python test_docx_convert.py document.docx output.md

# 批量转换（带目录）
python batch_convert.py ./docs -o ./output --toc

# 提取图片
python batch_convert.py ./docs --images

# 查看帮助
python batch_convert.py --help
```

### Python API

```python
from app.docx_parser import parse_docx, parse_docx_to_file
from app.docx_converter import convert_with_template

# 基本转换
md = parse_docx('document.docx')

# 带目录转换
md = parse_docx('document.docx', generate_toc=True)

# 使用模板
md = convert_with_template('document.docx', 'docs')

# 保存到文件
parse_docx_to_file('document.docx', 'output.md', generate_toc=True)
```

---

## 📦 功能详情

### 第一阶段：基础功能 ✅

| 功能 | 说明 | 状态 |
|------|------|------|
| 标题转换 | H1-H6 标题 | ✅ |
| 段落转换 | 保持段落结构 | ✅ |
| 粗体格式 | `**text**` | ✅ |
| 斜体格式 | `*text*` | ✅ |

### 第二阶段：高级功能 ✅

| 功能 | 说明 | 状态 |
|------|------|------|
| 表格转换 | Markdown 表格 | ✅ |
| 列表支持 | 有序/无序列表 | ✅ |
| 图片提取 | 可选提取到目录 | ✅ |
| 超链接 | 保持链接 | ✅ |
| **结构保证** | **表格不移动** | ✅ |

### 第三阶段：增强功能 ✅

| 功能 | 说明 | 状态 |
|------|------|------|
| 自动目录 | 生成可点击 TOC | ✅ |
| 批量处理 | 转换整个目录 | ✅ |
| 模板系统 | 5 种预定义模板 | ✅ |
| 自定义选项 | 灵活配置 | ✅ |

---

## 🎨 模板系统

| 模板 | 目录 | 图片 | 适用场景 |
|------|------|------|----------|
| `default` | ❌ | ❌ | 通用 |
| `github` | ❌ | ✅ | README |
| `docs` | ✅ | ✅ | 技术文档 |
| `blog` | ✅ | ✅ | 博客文章 |
| `minimal` | ❌ | ❌ | 简单笔记 |

```python
# 使用模板
md = convert_with_template('document.docx', 'docs')
```

---

## 📊 测试结果

### 综合测试：33/33 通过 ✅

```
✅ 第一阶段：基础功能测试    5/5
✅ 第二阶段：高级功能测试    5/5
✅ 第三阶段：目录生成测试    4/4
✅ 第三阶段：模板系统测试    7/7
✅ 第三阶段：批量处理测试    5/5
✅ 文件保存测试              3/3
✅ 边界情况测试              4/4

📈 成功率：100%
```

### 性能数据

| 文档大小 | 转换时间 | 输出大小 |
|----------|----------|----------|
| 5 KB | 0.02s | 1 KB |
| 20 KB | 0.05s | 5 KB |
| 100 KB | 0.15s | 25 KB |
| 1 MB | 0.8s | 200 KB |

---

## 📁 项目结构

```
doc-tools/
├── app/
│   ├── __init__.py
│   ├── docx_parser.py        # DOCX 解析器（核心）
│   ├── docx_converter.py     # 模板系统
│   ├── xmind_parser.py       # XMind 解析
│   └── xmind_generator.py    # XMind 生成
├── batch_convert.py          # 批量转换工具
├── test_docx_convert.py      # 命令行工具
├── comprehensive_test.py     # 综合测试
├── requirements.txt          # 依赖
├── README.md                 # 本文档
├── EXAMPLES.md               # 使用示例
├── DEMO.md                   # 功能演示
├── TEST_REPORT.md            # 测试报告
└── FINAL_SUMMARY.md          # 项目总结
```

---

## 📖 文档

- **[EXAMPLES.md](EXAMPLES.md)** - 详细使用示例
- **[DEMO.md](DEMO.md)** - 功能演示脚本
- **[TEST_REPORT.md](TEST_REPORT.md)** - 测试报告
- **[FINAL_SUMMARY.md](FINAL_SUMMARY.md)** - 项目总结
- **[STAGE3_COMPLETE.md](STAGE3_COMPLETE.md)** - 第三阶段总结

---

## 🔧 命令行选项

### batch_convert.py

```bash
python batch_convert.py <input_dir> [选项]

选项:
  -o, --output DIR      输出目录（默认与输入目录相同）
  --toc                 自动生成目录
  --toc-level N         目录最大标题级别（默认 3）
  --images              提取图片
  -q, --quiet           安静模式（不显示进度）
  -h, --help            显示帮助
```

### test_docx_convert.py

```bash
python test_docx_convert.py <input.docx> <output.md> [选项]

选项:
  --toc                 生成目录
  --toc-level N         目录最大级别（默认 3）
  --images              提取图片
  --template NAME       使用模板（default/docs/blog/minimal）
```

---

## 🎯 使用场景

### 场景 1：技术文档迁移

```bash
python batch_convert.py ./old-docs -o ./new-docs --toc
```

### 场景 2：GitHub README

```python
readme = convert_with_template('project.docx', 'github')
```

### 场景 3：博客发布

```python
blog = convert_with_template('article.docx', 'blog')
```

### 场景 4：批量归档

```bash
python batch_convert.py ./archive --images --toc
```

---

## ✅ 验收标准

| 标准 | 状态 |
|------|------|
| 功能完整 | ✅ |
| 测试通过 | ✅ 33/33 |
| 文档完善 | ✅ |
| 性能达标 | ✅ |
| 结构保证 | ✅ |
| 生产就绪 | ✅ |

---

## 📝 更新日志

### v0.3.0 (2026-03-05)

**新增：**
- ✅ 自动目录生成（TOC）
- ✅ 批量处理工具
- ✅ 模板系统（5 种模板）
- ✅ 完整的测试套件（33 项测试）

**修复：**
- ✅ 表格位置 bug（表格现在保留在原章节）

### v0.2.0 (2026-03-04)

- ✅ 表格转换
- ✅ 列表支持
- ✅ 图片提取
- ✅ 超链接支持

### v0.1.0 (2026-03-03)

- ✅ 基础 DOCX 转 Markdown
- ✅ 标题、段落、格式支持

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可证

MIT License

---

**最后更新：** 2026-03-05  
**维护者：** DOC-Tools Team
