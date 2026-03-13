#!/usr/bin/env python3
"""
测试表格位置：确保表格保留在原来的章节位置，不会移动到其他章节
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx import Document
from app.docx_parser import parse_docx, parse_docx_to_file

# 创建测试文档：表格在特定位置
doc = Document()

print("📝 创建测试文档（表格在不同章节）...")

# 第一章
doc.add_heading('第一章：概述', level=1)
doc.add_paragraph('这是第一章的介绍内容。')
doc.add_paragraph('在第一章中，我们有一个表格：')

# 第一章的表格
table1 = doc.add_table(rows=2, cols=2)
table1.rows[0].cells[0].text = '项目'
table1.rows[0].cells[1].text = '状态'
table1.rows[1].cells[0].text = '开发'
table1.rows[1].cells[1].text = '完成'

doc.add_paragraph('这是第一章表格后的内容，很重要。')

# 第二章
doc.add_heading('第二章：详情', level=1)
doc.add_paragraph('这是第二章的介绍内容。')

# 第二章的表格
table2 = doc.add_table(rows=2, cols=2)
table2.rows[0].cells[0].text = '名称'
table2.rows[0].cells[1].text = '值'
table2.rows[1].cells[0].text = '测试'
table2.rows[1].cells[1].text = '100'

doc.add_paragraph('这是第二章表格后的内容。')

# 第三章（没有表格）
doc.add_heading('第三章：总结', level=1)
doc.add_paragraph('这是第三章的内容，没有表格。')

# 保存
test_docx = '/tmp/test_table_position.docx'
test_md = '/tmp/test_table_position.md'
doc.save(test_docx)
print(f"✅ 测试文档已保存：{test_docx}")

# 解析
print("\n🔄 开始解析...")
markdown = parse_docx(test_docx)

with open(test_md, 'w', encoding='utf-8') as f:
    f.write(markdown)

print(f"💾 转换结果已保存：{test_md}")

# 显示结果
print("\n" + "="*70)
print("📄 转换结果")
print("="*70)
print(markdown)
print("="*70)

# 验证位置
print("\n✅ 验证表格位置:")

lines = markdown.split('\n')

# 查找关键内容的位置
positions = {}
for i, line in enumerate(lines):
    if '第一章：概述' in line and line.startswith('#'):
        positions['第一章标题'] = i
    elif '第二章：详情' in line and line.startswith('#'):
        positions['第二章标题'] = i
    elif '第三章：总结' in line and line.startswith('#'):
        positions['第三章标题'] = i
    elif '| 项目 | 状态 |' in line:
        positions['表格 1(第一章)'] = i
    elif '| 名称 | 值 |' in line:
        positions['表格 2(第二章)'] = i
    elif '第一章表格后' in line:
        positions['第一章表格后文本'] = i
    elif '第二章表格后' in line:
        positions['第二章表格后文本'] = i

print("\n内容顺序（按行号）:")
sorted_items = sorted(positions.items(), key=lambda x: x[1])
for name, pos in sorted_items:
    print(f"  行 {pos:2}: {name}")

# 验证逻辑
print("\n验证结果:")
checks = [
    ("表格 1 在第一章标题之后", positions.get('表格 1(第一章)', 0) > positions.get('第一章标题', 0)),
    ("表格 1 在第二章标题之前", positions.get('表格 1(第一章)', 0) < positions.get('第二章标题', 0)),
    ("表格 1 在'第一章表格后文本'之前", positions.get('表格 1(第一章)', 0) < positions.get('第一章表格后文本', 0)),
    ("表格 2 在第二章标题之后", positions.get('表格 2(第二章)', 0) > positions.get('第二章标题', 0)),
    ("表格 2 在第三章标题之前", positions.get('表格 2(第二章)', 0) < positions.get('第三章标题', 0)),
    ("表格 2 在'第二章表格后文本'之前", positions.get('表格 2(第二章)', 0) < positions.get('第二章表格后文本', 0)),
    ("表格 1 在表格 2 之前", positions.get('表格 1(第一章)', 0) < positions.get('表格 2(第二章)', 0)),
]

passed = 0
failed = 0
for name, result in checks:
    status = "✅" if result else "❌"
    print(f"  {status} {name}")
    if result:
        passed += 1
    else:
        failed += 1

print(f"\n📊 结果：{passed}/{len(checks)} 通过")

if failed == 0:
    print("\n🎉 表格位置完全正确！所有章节的表格都在正确位置，没有移动到其他章节！")
else:
    print(f"\n⚠️  有 {failed} 项测试未通过，表格可能移动到了错误的章节")

print(f"\n查看完整转换结果：{test_md}")
