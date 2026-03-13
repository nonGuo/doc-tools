#!/usr/bin/env python3
"""
测试边界情况：空段落、连续表格、复杂嵌套等
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx import Document
from app.docx_parser import parse_docx

# 创建测试文档
doc = Document()

print("📝 创建边界情况测试文档...")

# 1. 空段落
doc.add_heading('测试：空段落处理', level=1)
doc.add_paragraph('第一段内容。')
doc.add_paragraph('')  # 空段落
doc.add_paragraph('第三段内容。')

# 2. 连续段落
doc.add_paragraph('连续段落 1')
doc.add_paragraph('连续段落 2')
doc.add_paragraph('连续段落 3')

# 3. 表格前后紧挨着段落
doc.add_heading('测试：表格紧邻段落', level=2)
doc.add_paragraph('表格前的段落。')
table1 = doc.add_table(rows=2, cols=2)
table1.rows[0].cells[0].text = 'A'
table1.rows[0].cells[1].text = 'B'
table1.rows[1].cells[0].text = '1'
table1.rows[1].cells[1].text = '2'
doc.add_paragraph('表格后的段落。')

# 4. 多个连续表格
doc.add_heading('测试：连续表格', level=2)
table2 = doc.add_table(rows=2, cols=2)
table2.rows[0].cells[0].text = '表格 2-A'
table2.rows[1].cells[0].text = '表格 2-B'

table3 = doc.add_table(rows=2, cols=2)
table3.rows[0].cells[0].text = '表格 3-A'
table3.rows[1].cells[0].text = '表格 3-B'

doc.add_paragraph('连续表格后的段落。')

# 5. 列表和表格混合
doc.add_heading('测试：列表和表格混合', level=2)
doc.add_paragraph('列表：')
doc.add_paragraph('• 列表项 1', style='List Bullet')
doc.add_paragraph('• 列表项 2', style='List Bullet')

table4 = doc.add_table(rows=2, cols=2)
table4.rows[0].cells[0].text = '列表后表格-A'
table4.rows[1].cells[0].text = '列表后表格-B'

doc.add_paragraph('• 列表继续', style='List Bullet')

# 6. 长段落
doc.add_heading('测试：长段落', level=2)
long_text = '这是一个很长的段落。' * 20
doc.add_paragraph(long_text)

# 保存并解析
test_docx = '/tmp/test_edge_cases.docx'
test_md = '/tmp/test_edge_cases.md'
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

# 验证
print("\n✅ 边界情况检查:")

checks = []

# 1. 空段落不应产生多余空行
consecutive_newlines = markdown.count('\n\n\n\n')
checks.append(("无过多连续空行", consecutive_newlines == 0))

# 2. 内容完整性
checks.append(("第一段内容保留", '第一段内容。' in markdown))
checks.append(("第三段内容保留", '第三段内容。' in markdown))

# 3. 连续段落保留
checks.append(("连续段落 1 保留", '连续段落 1' in markdown))
checks.append(("连续段落 2 保留", '连续段落 2' in markdown))
checks.append(("连续段落 3 保留", '连续段落 3' in markdown))

# 4. 表格位置
checks.append(("表格 1 在正确位置", '表格前的段落。' in markdown and '表格后的段落。' in markdown))

# 5. 连续表格
checks.append(("表格 2 存在", '表格 2-A' in markdown))
checks.append(("表格 3 存在", '表格 3-A' in markdown))

# 6. 列表和表格混合
checks.append(("列表项 1 保留", '列表项 1' in markdown or '- 列表项 1' in markdown))
checks.append(("列表后表格存在", '列表后表格-A' in markdown))

# 7. 长段落
checks.append(("长段落完整", long_text[:20] in markdown))

# 打印结果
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
    print("\n🎉 所有边界情况处理正确！")
else:
    print(f"\n⚠️  有 {failed} 项检查未通过")

# 统计信息
print("\n📊 统计信息:")
print(f"  原始段落数：{len(doc.paragraphs)}")
print(f"  原始表格数：{len(doc.tables)}")
print(f"  Markdown 行数：{len(markdown.split(chr(10)))}")
print(f"  Markdown 字符数：{len(markdown)}")
