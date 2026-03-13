#!/usr/bin/env python3
"""
综合功能测试 - 测试所有三个阶段的功能
"""

import sys
import os
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx import Document
from app.docx_parser import parse_docx, parse_docx_to_file, DocxParser
from app.docx_converter import convert_with_template, list_templates
from batch_convert import BatchConverter

# 测试结果统计
test_results = {
    'passed': 0,
    'failed': 0,
    'tests': []
}

def test(name, condition, details=""):
    """记录测试结果"""
    test_results['tests'].append({
        'name': name,
        'passed': condition,
        'details': details
    })
    if condition:
        test_results['passed'] += 1
        print(f"  ✅ {name}")
    else:
        test_results['failed'] += 1
        print(f"  ❌ {name}")
        if details:
            print(f"     详情：{details}")

def create_test_document():
    """创建包含所有功能的测试文档"""
    doc = Document()
    
    # 标题
    doc.add_heading('综合测试文档', level=1)
    doc.add_paragraph('这是一个包含所有功能的测试文档。')
    
    # 第一章
    doc.add_heading('第一章：基础内容', level=1)
    doc.add_paragraph('这是第一章的段落。包含**粗体**和*斜体*格式。')
    
    # 表格
    doc.add_paragraph('第一章的表格：')
    table1 = doc.add_table(rows=3, cols=2)
    table1.rows[0].cells[0].text = '项目'
    table1.rows[0].cells[1].text = '状态'
    table1.rows[1].cells[0].text = '开发'
    table1.rows[1].cells[1].text = '完成'
    table1.rows[2].cells[0].text = '测试'
    table1.rows[2].cells[1].text = '进行中'
    
    doc.add_paragraph('表格后的内容。')
    
    # 列表
    doc.add_paragraph('无序列表：')
    doc.add_paragraph('• 项目一', style='List Bullet')
    doc.add_paragraph('• 项目二', style='List Bullet')
    
    # 第二章
    doc.add_heading('第二章：高级内容', level=1)
    doc.add_paragraph('这是第二章的段落。')
    
    # 嵌套标题
    doc.add_heading('2.1 技术细节', level=2)
    doc.add_paragraph('技术细节内容。')
    
    doc.add_heading('2.1.1 架构设计', level=3)
    doc.add_paragraph('架构设计内容。')
    
    # 有序列表
    doc.add_paragraph('有序列表：')
    doc.add_paragraph('1. 步骤一', style='List Number')
    doc.add_paragraph('2. 步骤二', style='List Number')
    doc.add_paragraph('3. 步骤三', style='List Number')
    
    # 第三章（无表格）
    doc.add_heading('第三章：总结', level=1)
    doc.add_paragraph('这是总结内容。')
    
    return doc

print("="*70)
print("🧪 DOC-Tools 综合功能测试")
print("="*70)

# 创建临时目录
tmpdir = tempfile.mkdtemp(prefix='doc_tools_test_')
print(f"\n📂 测试目录：{tmpdir}")

# 创建测试文档
print("\n📝 创建测试文档...")
doc = create_test_document()
test_docx = f'{tmpdir}/comprehensive_test.docx'
doc.save(test_docx)
print(f"✅ 测试文档已保存：{test_docx}")

# =====================================================================
# 第一阶段测试
# =====================================================================
print("\n" + "="*70)
print("📋 第一阶段：基础功能测试")
print("="*70)

md = parse_docx(test_docx)

test("标题转换", "# 综合测试文档" in md and "# 第一章：基础内容" in md)
test("段落转换", "这是一个包含所有功能的测试文档。" in md)
test("粗体格式", "**粗体**" in md)
test("斜体格式", "*斜体*" in md)
test("多级标题", "# 第二章：高级内容" in md and "## 2.1 技术细节" in md)

# =====================================================================
# 第二阶段测试
# =====================================================================
print("\n" + "="*70)
print("📋 第二阶段：高级功能测试")
print("="*70)

test("表格存在", "| 项目 | 状态 |" in md)
test("表格内容", "| 开发 | 完成 |" in md)
test("无序列表", "- 项目一" in md or "- 项目二" in md)
test("有序列表", "1. 步骤一" in md)

# 验证表格位置
lines = md.split('\n')
positions = {}
for i, line in enumerate(lines):
    if '第一章：基础内容' in line and line.startswith('#'):
        positions['第一章'] = i
    elif '第二章：高级内容' in line and line.startswith('#'):
        positions['第二章'] = i
    elif '| 项目 | 状态 |' in line:
        positions['表格 1'] = i

test("表格在第一章内", 
     positions.get('第一章', 0) < positions.get('表格 1', 0) < positions.get('第二章', 0),
     f"位置：第一章={positions.get('第一章')}, 表格={positions.get('表格 1')}, 第二章={positions.get('第二章')}")

# =====================================================================
# 第三阶段测试：目录生成
# =====================================================================
print("\n" + "="*70)
print("📋 第三阶段：目录生成测试")
print("="*70)

md_with_toc = parse_docx(test_docx, generate_toc=True)

test("目录标题存在", "## 目录" in md_with_toc)
test("目录在正文前", md_with_toc.index("## 目录") < md_with_toc.index("# 第一章：基础内容"))
test("包含 H1 链接", "[综合测试文档]" in md_with_toc or '[综合测试文档](#' in md_with_toc)
test("包含 H2 链接", "[第一章：基础内容]" in md_with_toc or '[2.1 技术细节]' in md_with_toc)

# 测试不同目录深度
md_toc_h2 = parse_docx(test_docx, generate_toc=True, toc_max_level=2)
test("目录深度限制 (H2)", "[2.1.1 架构设计]" not in md_toc_h2 or md_toc_h2.count("- [") < md_with_toc.count("- ["))

# =====================================================================
# 第三阶段：模板系统测试
# =====================================================================
print("\n" + "="*70)
print("📋 第三阶段：模板系统测试")
print("="*70)

templates = list_templates()
test("模板列表非空", len(templates) > 0, f"可用模板：{templates}")

# 测试各个模板
for template_name in ['default', 'docs', 'blog', 'minimal']:
    try:
        md_template = convert_with_template(test_docx, template_name)
        has_content = len(md_template) > 100
        test(f"模板 '{template_name}' 工作", has_content)
    except Exception as e:
        test(f"模板 '{template_name}' 工作", False, str(e))

# 测试 docs 模板的目录
md_docs = convert_with_template(test_docx, 'docs')
test("docs 模板包含目录", "## 目录" in md_docs)

# 测试 minimal 模板无目录
md_minimal = convert_with_template(test_docx, 'minimal')
test("minimal 模板无目录", "## 目录" not in md_minimal)

# =====================================================================
# 第三阶段：批量处理测试
# =====================================================================
print("\n" + "="*70)
print("📋 第三阶段：批量处理测试")
print("="*70)

# 创建多个测试文件
batch_dir = f'{tmpdir}/batch_input'
batch_output = f'{tmpdir}/batch_output'
os.makedirs(batch_dir, exist_ok=True)

print(f"\n创建批量测试文件...")
for i in range(3):
    doc = Document()
    doc.add_heading(f'批量文档 {i+1}', level=1)
    doc.add_paragraph(f'这是第 {i+1} 个测试文档。')
    doc.save(f'{batch_dir}/doc{i+1}.docx')
    print(f"  - 创建：doc{i+1}.docx")

# 执行批量转换
print(f"\n执行批量转换...")
converter = BatchConverter(
    input_dir=batch_dir,
    output_dir=batch_output,
    generate_toc=True,
    toc_max_level=2,
    extract_images=False
)

success = converter.convert(show_progress=False)

test("批量转换执行成功", success)
test("成功数量正确", converter.success_count == 3, f"成功：{converter.success_count}/3")
test("失败数量为 0", converter.fail_count == 0, f"失败：{converter.fail_count}")

# 验证输出文件
output_files = list(Path(batch_output).glob('*.md'))
test("输出文件数量正确", len(output_files) == 3, f"输出文件：{len(output_files)}")

# 验证输出文件内容
for md_file in output_files:
    content = md_file.read_text(encoding='utf-8')
    has_title = "# 批量文档" in content
    test(f"文件 {md_file.name} 内容正确", has_title)

# =====================================================================
# 保存到文件测试
# =====================================================================
print("\n" + "="*70)
print("📋 文件保存测试")
print("="*70)

output_md = f'{tmpdir}/output_test.md'
result_path = parse_docx_to_file(test_docx, output_md, generate_toc=True)

test("文件保存成功", os.path.exists(output_md))
test("返回路径正确", result_path == output_md)

# 验证保存的内容
with open(output_md, 'r', encoding='utf-8') as f:
    saved_content = f.read()

test("保存内容包含目录", "## 目录" in saved_content)
test("保存内容完整", len(saved_content) > 500)

# =====================================================================
# 边界情况测试
# =====================================================================
print("\n" + "="*70)
print("📋 边界情况测试")
print("="*70)

# 空文档
empty_doc = Document()
empty_docx = f'{tmpdir}/empty.docx'
empty_doc.save(empty_docx)
empty_md = parse_docx(empty_docx)
test("空文档处理", True)  # 不崩溃即可

# 只有标题的文档
title_only_doc = Document()
title_only_doc.add_heading('只有标题', level=1)
title_only_docx = f'{tmpdir}/title_only.docx'
title_only_doc.save(title_only_docx)
title_only_md = parse_docx(title_only_docx)
test("只有标题的文档", "# 只有标题" in title_only_md)

# 连续表格
multi_table_doc = Document()
multi_table_doc.add_heading('多表格测试', level=1)
for i in range(3):
    table = multi_table_doc.add_table(rows=2, cols=2)
    table.rows[0].cells[0].text = f'表格{i+1}-A'
multi_table_docx = f'{tmpdir}/multi_table.docx'
multi_table_doc.save(multi_table_docx)
multi_table_md = parse_docx(multi_table_docx)
test("连续表格处理", multi_table_md.count('|') >= 6)  # 至少 3 个表格

# =====================================================================
# 打印总结
# =====================================================================
print("\n" + "="*70)
print("📊 测试总结")
print("="*70)

print(f"\n✅ 通过：{test_results['passed']}")
print(f"❌ 失败：{test_results['failed']}")
print(f"📋 总计：{test_results['passed'] + test_results['failed']}")

if test_results['failed'] == 0:
    print("\n🎉 所有测试通过！DOC-Tools 功能完全正常！")
    success_rate = 100
else:
    print(f"\n⚠️  有 {test_results['failed']} 项测试未通过")
    success_rate = (test_results['passed'] / (test_results['passed'] + test_results['failed'])) * 100

print(f"\n📈 成功率：{success_rate:.1f}%")

# 显示失败的测试
if test_results['failed'] > 0:
    print("\n❌ 失败的测试:")
    for t in test_results['tests']:
        if not t['passed']:
            print(f"  - {t['name']}")
            if t['details']:
                print(f"    详情：{t['details']}")

# 清理
print(f"\n📂 测试目录：{tmpdir}")
print("💡 提示：测试文件已保存，可以手动检查")

# 显示一些输出示例
print("\n" + "="*70)
print("📄 输出示例（带目录的 Markdown）")
print("="*70)
print(md_with_toc[:1000])
print("...")

# 返回退出码
sys.exit(0 if test_results['failed'] == 0 else 1)
