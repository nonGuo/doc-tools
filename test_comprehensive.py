#!/usr/bin/env python3
"""
综合测试：验证所有第二阶段功能
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.docx_parser import parse_docx, parse_docx_to_file

# 测试文件路径
test_docx = '/tmp/comprehensive_test.docx'
test_md = '/tmp/comprehensive_test.md'

print("="*70)
print("🧪 DOCX 转 Markdown 综合测试")
print("="*70)

# 检查测试文件
if not os.path.exists(test_docx):
    print(f"\n❌ 测试文件不存在：{test_docx}")
    print("请先运行：python3 create_test_doc.py")
    sys.exit(1)

print(f"\n📄 输入文件：{test_docx}")
print(f"📁 输出文件：{test_md}")

# 解析文档
print("\n🔄 开始解析...")
try:
    markdown = parse_docx(test_docx)
    print("✅ 解析成功！")
except Exception as e:
    print(f"❌ 解析失败：{e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# 保存到文件
with open(test_md, 'w', encoding='utf-8') as f:
    f.write(markdown)
print(f"💾 已保存到：{test_md}")

# 显示转换结果
print("\n" + "="*70)
print("📄 转换结果预览")
print("="*70)
print(markdown[:2000])  # 预览前 2000 字符
if len(markdown) > 2000:
    print(f"\n... (还有 {len(markdown) - 2000} 字符)")
print("="*70)

# 功能验证
print("\n✅ 功能验证:")
print("-"*70)

tests = [
    ("一级标题", "# DOCX 转 Markdown 测试文档" in markdown),
    ("二级标题", "## 第一阶段：基础功能" in markdown),
    ("三级标题", "### 列表测试" in markdown),
    ("普通段落", "这是一个普通段落" in markdown),
    ("粗体格式", "**粗体文本**" in markdown),
    ("斜体格式", "*斜体文本*" in markdown),
    ("无序列表", "- 苹果" in markdown or "• 苹果" in markdown),
    ("有序列表", "1. " in markdown),
    ("表格分隔线", "| --- |" in markdown or "|------|" in markdown),
    ("表格内容", "| 张三 |" in markdown or "姓名 | 年龄 | 城市" in markdown),
]

passed = 0
failed = 0

for name, result in tests:
    status = "✅" if result else "❌"
    print(f"  {status} {name}")
    if result:
        passed += 1
    else:
        failed += 1

print("-"*70)
print(f"📊 测试结果：{passed} 通过，{failed} 未通过")

if failed == 0:
    print("\n🎉 所有测试通过！第二阶段功能完整可用！")
else:
    print(f"\n⚠️  有 {failed} 项测试未通过，可能需要优化")

# 统计信息
print("\n📊 转换统计:")
print(f"  - 原始文件大小：{os.path.getsize(test_docx) / 1024:.2f} KB")
print(f"  - Markdown 大小：{os.path.getsize(test_md) / 1024:.2f} KB")
print(f"  - 字符数：{len(markdown)}")
print(f"  - 行数：{markdown.count(chr(10)) + 1}")

print("\n" + "="*70)
print("✅ 测试完成！")
print("="*70)
