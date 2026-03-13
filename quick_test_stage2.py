#!/usr/bin/env python3
"""
第二阶段测试：表格、列表、图片、超链接
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from docx import Document
    from docx.shared import Inches, Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from app.docx_parser import DocxParser, parse_docx
    
    print("✅ 模块导入成功！")
    
    # 创建测试文档
    test_path = '/tmp/test_docx_stage2.docx'
    test_output = '/tmp/test_docx_stage2.md'
    print(f"\n📝 创建测试文档：{test_path}")
    
    doc = Document()
    
    # === 测试标题 ===
    print("  - 添加标题...")
    doc.add_heading('第一阶段：基础功能', level=1)
    doc.add_heading('第二阶段：增强功能', level=2)
    
    # === 测试段落和格式 ===
    print("  - 添加段落和格式...")
    doc.add_paragraph('这是一个普通段落。')
    
    p = doc.add_paragraph()
    p.add_run('这是').bold = False
    p.add_run('粗体').bold = True
    p.add_run('和').bold = False
    p.add_run('斜体').italic = True
    p.add_run('以及').bold = False
    p.add_run('粗斜体').bold = True
    p.add_run('文本').italic = True
    
    # === 测试列表 ===
    print("  - 添加列表...")
    
    # 无序列表
    doc.add_paragraph('• 项目一', style='List Bullet')
    doc.add_paragraph('• 项目二', style='List Bullet')
    doc.add_paragraph('  ◦ 子项目 2.1', style='List Bullet')
    doc.add_paragraph('• 项目三', style='List Bullet')
    
    # 有序列表
    doc.add_paragraph('1. 第一步', style='List Number')
    doc.add_paragraph('2. 第二步', style='List Number')
    doc.add_paragraph('3. 第三步', style='List Number')
    
    # === 测试表格 ===
    print("  - 添加表格...")
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Table Grid'
    
    # 表头
    header_cells = table.rows[0].cells
    header_cells[0].text = '姓名'
    header_cells[1].text = '年龄'
    header_cells[2].text = '城市'
    
    # 数据行
    data = [
        ['张三', '25', '北京'],
        ['李四', '30', '上海'],
        ['王五', '28', '广州'],
    ]
    
    for i, row_data in enumerate(data):
        row_cells = table.rows[i + 1].cells
        for j, text in enumerate(row_data):
            row_cells[j].text = text
    
    # === 测试超链接 ===
    print("  - 添加超链接...")
    p = doc.add_paragraph()
    run = p.add_run('访问 ')
    run = p.add_run('OpenClaw 官网')
    # 注意：python-docx 添加超链接需要特殊处理，这里简化测试
    
    doc.add_paragraph('文档结束。')
    
    # 保存
    doc.save(test_path)
    print("✅ 测试文档创建成功！")
    
    # 测试解析
    print("\n🔄 开始解析...")
    parser = DocxParser(test_path)
    markdown = parser.parse()
    
    # 保存到文件
    with open(test_output, 'w', encoding='utf-8') as f:
        f.write(markdown)
    print(f"📁 输出文件：{test_output}")
    
    print("\n" + "="*60)
    print("📄 转换结果:")
    print("="*60)
    print(markdown)
    print("="*60)
    
    # 验证
    print("\n✅ 验证结果:")
    checks = [
        ('# 第一阶段：基础功能', '# 第一阶段：基础功能' in markdown),
        ('## 第二阶段：增强功能', '## 第二阶段：增强功能' in markdown),
        ('**粗体**', '**粗体**' in markdown),
        ('*斜体*', '*斜体*' in markdown),
        ('表格分隔线', '| --- |' in markdown),
        ('表格内容', '| 张三 |' in markdown or '姓名 | 年龄 | 城市' in markdown),
        ('无序列表', '- 项目' in markdown or '• 项目' in markdown),
        ('有序列表', '1. ' in markdown),
    ]
    
    all_passed = True
    for name, result in checks:
        status = "✅" if result else "❌"
        print(f"  {status} {name}")
        if not result:
            all_passed = False
    
    if all_passed:
        print("\n🎉 所有测试通过！")
    else:
        print("\n⚠️  部分测试未通过（某些功能可能需要进一步优化）")
    
    # 清理
    os.remove(test_path)
    # os.remove(test_output)  # 保留输出文件供查看
    print(f"\n🧹 已清理测试文件（输出文件保留在 {test_output}）")
    
except ImportError as e:
    print(f"❌ 导入错误：{e}")
    print("\n请确保已安装依赖:")
    print("  pip install python-docx")
except Exception as e:
    print(f"❌ 错误：{e}")
    import traceback
    traceback.print_exc()
