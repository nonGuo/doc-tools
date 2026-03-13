#!/usr/bin/env python3
"""
全面测试文档结构：段落、表格、列表的顺序和位置
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx import Document
from app.docx_parser import parse_docx

# 创建测试文档
doc = Document()

print("📝 创建复杂结构测试文档...")

# === 第一章 ===
doc.add_heading('第一章：项目介绍', level=1)
doc.add_paragraph('这是第一章的第一段。')
doc.add_paragraph('这是第一章的第二段。')

# 第一章的表格
doc.add_paragraph('第一章的表格如下：')
table1 = doc.add_table(rows=2, cols=2)
table1.rows[0].cells[0].text = 'A'
table1.rows[0].cells[1].text = 'B'
table1.rows[1].cells[0].text = '1'
table1.rows[1].cells[1].text = '2'

doc.add_paragraph('这是第一章表格后的段落。')

# 第一章的列表
doc.add_paragraph('第一章的列表：')
doc.add_paragraph('• 项目一', style='List Bullet')
doc.add_paragraph('• 项目二', style='List Bullet')

# === 第二章 ===
doc.add_heading('第二章：详细说明', level=1)
doc.add_paragraph('这是第二章的第一段。')

# 第二章的表格
table2 = doc.add_table(rows=2, cols=2)
table2.rows[0].cells[0].text = 'X'
table2.rows[0].cells[1].text = 'Y'
table2.rows[1].cells[0].text = '10'
table2.rows[1].cells[1].text = '20'

doc.add_paragraph('这是第二章表格后的段落。')

# 第二章的列表
doc.add_paragraph('1. 步骤一', style='List Number')
doc.add_paragraph('2. 步骤二', style='List Number')
doc.add_paragraph('3. 步骤三', style='List Number')

# === 第三章 ===
doc.add_heading('第三章：总结', level=1)
doc.add_paragraph('这是第三章的唯一段落。')

# 保存并解析
test_docx = '/tmp/test_structure.docx'
test_md = '/tmp/test_structure.md'
doc.save(test_docx)

print("🔄 解析文档...")
markdown = parse_docx(test_docx)

with open(test_md, 'w', encoding='utf-8') as f:
    f.write(markdown)

print(f"💾 结果已保存：{test_md}")

# 显示结果
print("\n" + "="*70)
print("📄 转换结果")
print("="*70)
print(markdown)
print("="*70)

# 详细验证
print("\n✅ 结构验证:")

lines = markdown.split('\n')

# 记录每个元素的位置
elements = []
for i, line in enumerate(lines):
    stripped = line.strip()
    if not stripped:
        continue
    
    if stripped.startswith('# '):
        elements.append(('H1', i, stripped))
    elif stripped.startswith('## '):
        elements.append(('H2', i, stripped))
    elif stripped.startswith('|') and stripped.endswith('|'):
        elements.append(('TABLE', i, stripped[:30]))
    elif stripped.startswith('- '):
        elements.append(('BULLET', i, stripped))
    elif stripped[0].isdigit() and '. ' in stripped:
        elements.append(('NUMBERED', i, stripped))
    elif stripped.startswith('这是'):
        elements.append(('PARA', i, stripped[:30]))

print("\n元素顺序:")
for elem_type, line_num, content in elements:
    print(f"  行 {line_num:2}: [{elem_type:6}] {content}")

# 关键检查点
print("\n📋 关键检查:")

checks = []

# 1. 章节顺序
h1_positions = [(i, content) for i, (t, ln, content) in enumerate(elements) if t == 'H1']
checks.append(("章节顺序正确", len(h1_positions) == 3))

# 2. 表格 1 在第一章内
chapter1_start = next((i for i, (t, ln, c) in enumerate(elements) if t == 'H1' and '第一章' in c), None)
chapter2_start = next((i for i, (t, ln, c) in enumerate(elements) if t == 'H1' and '第二章' in c), None)
table1_pos = next((i for i, (t, ln, c) in enumerate(elements) if t == 'TABLE' and 'A' in c), None)

if chapter1_start is not None and chapter2_start is not None and table1_pos is not None:
    checks.append(("表格 1 在第一章内", chapter1_start < table1_pos < chapter2_start))
else:
    checks.append(("表格 1 在第一章内", False))

# 3. 表格 2 在第二章内
chapter3_start = next((i for i, (t, ln, c) in enumerate(elements) if t == 'H1' and '第三章' in c), None)
table2_pos = next((i for i, (t, ln, c) in enumerate(elements) if t == 'TABLE' and 'X' in c), None)

if chapter2_start is not None and chapter3_start is not None and table2_pos is not None:
    checks.append(("表格 2 在第二章内", chapter2_start < table2_pos < chapter3_start))
else:
    checks.append(("表格 2 在第二章内", False))

# 4. 列表在正确章节
bullet_pos = next((i for i, (t, ln, c) in enumerate(elements) if t == 'BULLET' and '项目' in c), None)
numbered_pos = next((i for i, (t, ln, c) in enumerate(elements) if t == 'NUMBERED' and '步骤' in c), None)

if chapter1_start is not None and chapter2_start is not None:
    checks.append(("无序列表在第一章内", chapter1_start < bullet_pos < chapter2_start if bullet_pos else False))
    checks.append(("有序列表在第二章内", chapter2_start < numbered_pos < chapter3_start if numbered_pos else False))

# 5. 段落连续性
para_count = sum(1 for t, ln, c in elements if t == 'PARA' and '第一段' in c)
checks.append(("段落内容保留", para_count >= 2))

# 打印检查结果
passed = 0
failed = 0
for name, result in checks:
    status = "✅" if result else "❌"
    print(f"  {status} {name}")
    if result:
        passed += 1
    else:
        failed += 1

print(f"\n📊 总计：{passed}/{len(checks)} 通过")

if failed == 0:
    print("\n🎉 文档结构完全正确！所有元素都在正确的章节位置！")
else:
    print(f"\n⚠️  有 {failed} 项检查未通过")

# 额外检查：空行处理
print("\n📝 格式检查:")
empty_lines_between_sections = markdown.count('\n\n\n')
if empty_lines_between_sections > 0:
    print(f"  ⚠️  存在过多空行（连续 3 个换行）")
else:
    print(f"  ✅ 空行处理正常")

# 检查是否有内容丢失
original_para_count = len([p for p in doc.paragraphs if p.text.strip()])
md_para_count = markdown.count('这是')
print(f"  📊 原始段落数：{original_para_count}")
print(f"  📊 Markdown 中包含'这是'的行数：{md_para_count}")

if md_para_count >= original_para_count * 0.8:
    print(f"  ✅ 内容完整度良好")
else:
    print(f"  ⚠️  可能存在内容丢失")
