# 📚 DOC-Tools 使用示例

本文档提供完整的使用示例，涵盖所有常见场景。

---

## 🚀 快速开始

### 最简单的用法

```bash
# 命令行转换单个文件
python test_docx_convert.py document.docx output.md
```

```python
# Python API
from app.docx_parser import parse_docx_to_file
parse_docx_to_file('document.docx', 'output.md')
```

---

## 📋 场景示例

### 场景 1：转换技术文档（带目录）

```python
from app.docx_parser import parse_docx

# 转换并自动生成目录（H1-H3）
markdown = parse_docx('technical-doc.docx', generate_toc=True)

# 保存到文件
with open('technical-doc.md', 'w', encoding='utf-8') as f:
    f.write(markdown)
```

**输出效果：**
```markdown
## 目录

- [项目概述](#项目概述)
  - [第一章：背景](#第一章背景)
  - [第二章：目标](#第二章目标)
- [技术方案](#技术方案)
  - [架构设计](#架构设计)
  - [实现细节](#实现细节)

# 项目概述

...
```

---

### 场景 2：批量转换整个项目文档

```bash
# 转换 docs 目录下所有 DOCX 文件
python batch_convert.py ./docs -o ./markdown-output --toc

# 提取图片
python batch_convert.py ./docs -o ./markdown-output --images

# 完整选项
python batch_convert.py ./docs -o ./output --toc --toc-level 2 --images
```

**输出：**
```
📁 找到 15 个 DOCX 文件
📂 输出目录：./output
⚙️  选项：目录=True, 图片=True

[1/15] 处理：guide.docx
  ✅ 成功 → guide.md (12.3 KB, 0.12s)

...

🎉 全部转换成功！
```

---

### 场景 3：使用模板快速转换

```python
from app.docx_converter import convert_with_template

# GitHub README 风格
readme = convert_with_template('readme.docx', 'github')

# 博客文章风格
blog_post = convert_with_template('article.docx', 'blog')

# 技术文档风格（带目录）
docs = convert_with_template('manual.docx', 'docs')

# 极简风格（仅核心内容）
notes = convert_with_template('notes.docx', 'minimal')
```

---

### 场景 4：自定义转换选项

```python
from app.docx_parser import DocxParser

# 完全自定义
parser = DocxParser(
    'document.docx',
    extract_images=True,        # 提取图片
    generate_toc=True,          # 生成目录
    toc_max_level=2,            # 目录只包含 H1-H2
    images_dir='./my-images'    # 自定义图片目录
)

markdown = parser.parse()
parser.parse_to_file('output.md')
```

---

### 场景 5：集成到工作流

```python
#!/usr/bin/env python3
"""
自动化文档转换脚本
"""

from pathlib import Path
from app.docx_parser import parse_docx_to_file
import shutil

def convert_and_organize():
    """转换并整理文档"""
    
    # 源目录和目标目录
    source_dir = Path('./word-docs')
    output_dir = Path('./markdown-docs')
    output_dir.mkdir(exist_ok=True)
    
    # 按类别转换
    categories = ['api', 'guide', 'tutorial']
    
    for category in categories:
        cat_dir = source_dir / category
        if not cat_dir.exists():
            continue
        
        output_cat_dir = output_dir / category
        output_cat_dir.mkdir(exist_ok=True)
        
        print(f"📁 处理类别：{category}")
        
        # 转换该类别下所有文档
        for docx_file in cat_dir.glob('*.docx'):
            output_file = output_cat_dir / docx_file.with_suffix('.md').name
            
            print(f"  转换：{docx_file.name}")
            
            parse_docx_to_file(
                str(docx_file),
                str(output_file),
                generate_toc=True,
                extract_images=True
            )
    
    print("✅ 所有文档转换完成！")

if __name__ == '__main__':
    convert_and_organize()
```

---

### 场景 6：GitHub README 生成

```python
from app.docx_converter import convert_with_template

# 从 Word 文档生成 README
readme_content = convert_with_template(
    'project-description.docx',
    'github',  # GitHub 风格模板
    extract_images=True  # 提取图片
)

# 保存为 README.md
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_content)

print("✅ README.md 生成成功！")
```

---

### 场景 7：博客文章发布

```python
from app.docx_converter import convert_with_template

# 转换博客文章
blog_post = convert_with_template(
    'blog-post.docx',
    'blog',  # 博客模板（H1-H2 目录）
    toc_max_level=2
)

# 添加 Front Matter（用于 Hexo/Hugo 等）
front_matter = """---
title: 我的博客文章
date: 2026-03-05
tags: [技术，分享]
---

"""

# 保存
with open('my-post.md', 'w', encoding='utf-8') as f:
    f.write(front_matter + blog_post)

print("✅ 博客文章准备就绪！")
```

---

### 场景 8：文档版本管理

```python
from app.docx_parser import parse_docx_to_file
from datetime import datetime
import os

def versioned_convert(docx_path, output_base_dir='versions'):
    """转换并保存为带版本的文件"""
    
    # 创建版本目录
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    version_dir = f"{output_base_dir}/{timestamp}"
    os.makedirs(version_dir, exist_ok=True)
    
    # 转换
    output_file = f"{version_dir}/{os.path.basename(docx_path).replace('.docx', '.md')}"
    
    parse_docx_to_file(
        docx_path,
        output_file,
        generate_toc=True,
        extract_images=True
    )
    
    # 创建最新版本符号链接
    latest_link = f"{output_base_dir}/latest"
    if os.path.islink(latest_link):
        os.unlink(latest_link)
    os.symlink(timestamp, latest_link)
    
    print(f"✅ 版本 {timestamp} 创建成功！")
    return output_file

# 使用
versioned_convert('document.docx')
```

---

## 🔧 高级用法

### 自定义模板

```python
from app.docx_converter import ConverterTemplate, TEMPLATES

# 创建自定义模板
custom_template = ConverterTemplate('my-template')
custom_template.set_option('generate_toc', True)
custom_template.set_option('toc_max_level', 3)
custom_template.set_option('extract_images', True)

# 注册模板
TEMPLATES['my-template'] = custom_template

# 使用
from app.docx_converter import convert_with_template
md = convert_with_template('doc.docx', 'my-template')
```

### 批量处理 API

```python
from batch_convert import BatchConverter

# 创建转换器
converter = BatchConverter(
    input_dir='./source',
    output_dir='./output',
    generate_toc=True,
    toc_max_level=2,
    extract_images=True
)

# 执行转换
success = converter.convert()

# 查看结果
print(f"成功：{converter.success_count}")
print(f"失败：{converter.fail_count}")
if converter.errors:
    for err in converter.errors:
        print(f"  - {err['file']}: {err['error']}")
```

---

## 📊 性能优化

### 大批量转换

```python
from concurrent.futures import ProcessPoolExecutor
from app.docx_parser import parse_docx_to_file
from pathlib import Path

def convert_single_file(args):
    """转换单个文件"""
    src, dst = args
    try:
        parse_docx_to_file(src, dst, generate_toc=True)
        return (src, True, None)
    except Exception as e:
        return (src, False, str(e))

# 准备文件列表
source_dir = Path('./large-docs')
output_dir = Path('./output')
output_dir.mkdir(exist_ok=True)

tasks = [
    (str(f), str(output_dir / f.with_suffix('.md').name))
    for f in source_dir.glob('*.docx')
]

# 并行处理（4 个进程）
with ProcessPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(convert_single_file, tasks))

# 统计
success = sum(1 for _, ok, _ in results if ok)
fail = len(results) - success

print(f"完成：{success} 成功，{fail} 失败")
```

---

## ⚠️ 常见问题

### Q1: 如何只转换特定章节？

```python
from app.docx_parser import DocxParser

parser = DocxParser('document.docx')
full_md = parser.parse()

# 提取特定章节（通过正则表达式）
import re
chapter = re.search(r'# 第二章.*?(?=# 第三章|$)', full_md, re.DOTALL)
if chapter:
    print(chapter.group())
```

### Q2: 如何保留 Word 中的批注？

目前不支持批注。如需保留，建议在转换前导出批注。

### Q3: 如何转换受保护的 DOCX 文件？

需要先解除保护，或使用密码打开后另存为无保护文件。

### Q4: 表格格式错乱怎么办？

- 确保使用标准表格（避免嵌套表格）
- 避免合并单元格（尚未完全支持）
- 检查表格是否有特殊样式

---

## 📞 更多帮助

```bash
# 查看批量工具帮助
python batch_convert.py --help

# 查看 API 文档
cat docs/api.md

# 查看使用指南
cat docs/docx-to-markdown.md
```

---

**版本：** v0.3.0  
**更新：** 2026-03-05
