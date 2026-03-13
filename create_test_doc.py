#!/usr/bin/env python3
"""
创建完整的测试 DOCX 文档，包含所有第二阶段功能
"""

from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

def create_comprehensive_test_doc():
    """创建包含所有功能的测试文档"""
    
    doc = Document()
    
    # === 1. 标题测试 ===
    print("📝 添加标题...")
    doc.add_heading('DOCX 转 Markdown 测试文档', level=1)
    doc.add_heading('第一阶段：基础功能', level=2)
    doc.add_heading('第二阶段：增强功能', level=2)
    
    # === 2. 段落测试 ===
    print("📝 添加段落...")
    doc.add_paragraph('这是一个普通段落，用于测试基本的文本转换功能。')
    doc.add_paragraph('这是另一个段落，包含多行文本。')
    
    # === 3. 文本格式测试 ===
    print("📝 添加格式文本...")
    
    # 粗体
    p = doc.add_paragraph()
    p.add_run('这是')
    p.add_run('粗体文本').bold = True
    p.add_run('的测试。')
    
    # 斜体
    p = doc.add_paragraph()
    p.add_run('这是')
    p.add_run('斜体文本').italic = True
    p.add_run('的测试。')
    
    # 粗斜体
    p = doc.add_paragraph()
    run = p.add_run('这是粗斜体文本')
    run.bold = True
    run.italic = True
    p.add_run('的测试。')
    
    # 混合格式
    p = doc.add_paragraph()
    p.add_run('普通文本，')
    p.add_run('粗体，').bold = True
    p.add_run('斜体，').italic = True
    p.add_run('粗斜体，').bold = True
    p.add_run('').italic = True
    p.add_run('结束。')
    
    # === 4. 列表测试 ===
    print("📝 添加列表...")
    
    doc.add_heading('列表测试', level=3)
    
    # 无序列表
    doc.add_paragraph('苹果', style='List Bullet')
    doc.add_paragraph('香蕉', style='List Bullet')
    doc.add_paragraph('橙子', style='List Bullet')
    
    # 嵌套无序列表
    doc.add_paragraph('水果', style='List Bullet')
    doc.add_paragraph('热带水果', style='List Bullet')
    doc.add_paragraph('芒果', style='List Bullet')
    doc.add_paragraph('菠萝', style='List Bullet')
    doc.add_paragraph('温带水果', style='List Bullet')
    doc.add_paragraph('苹果', style='List Bullet')
    doc.add_paragraph('梨', style='List Bullet')
    
    # 有序列表
    doc.add_paragraph('第一步：准备材料', style='List Number')
    doc.add_paragraph('第二步：编写代码', style='List Number')
    doc.add_paragraph('第三步：测试运行', style='List Number')
    doc.add_paragraph('第四步：部署上线', style='List Number')
    
    # === 5. 表格测试 ===
    print("📝 添加表格...")
    
    doc.add_heading('表格测试', level=3)
    
    # 简单表格
    doc.add_paragraph('员工信息表：')
    table = doc.add_table(rows=4, cols=3)
    table.style = 'Table Grid'
    
    # 表头
    headers = ['姓名', '年龄', '城市']
    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = header
    
    # 数据
    data = [
        ['张三', '25', '北京'],
        ['李四', '30', '上海'],
        ['王五', '28', '广州'],
    ]
    
    for i, row_data in enumerate(data):
        for j, text in enumerate(row_data):
            table.rows[i + 1].cells[j].text = text
    
    # 带格式的表格
    doc.add_paragraph('带格式的表格：')
    table2 = doc.add_table(rows=3, cols=2)
    table2.style = 'Table Grid'
    
    table2.rows[0].cells[0].text = '项目'
    table2.rows[0].cells[1].text = '状态'
    
    # 添加粗体单元格
    run = table2.rows[1].cells[0].paragraphs[0].runs[0]
    run.text = '开发'
    run.bold = True
    
    table2.rows[1].cells[1].text = '进行中'
    table2.rows[2].cells[0].text = '测试'
    table2.rows[2].cells[1].text = '未开始'
    
    # === 6. 代码块测试 ===
    print("📝 添加代码...")
    doc.add_heading('代码示例', level=3)
    doc.add_paragraph('这是一个 Python 函数：')
    
    code_para = doc.add_paragraph()
    code_run = code_para.add_run('def hello():\n    print("Hello, World!")')
    code_run.font.name = 'Courier New'
    
    # === 7. 混合内容 ===
    print("📝 添加混合内容...")
    doc.add_heading('混合内容测试', level=3)
    
    doc.add_paragraph('以下是一个完整的示例：')
    
    doc.add_paragraph('特点：', style='List Bullet')
    doc.add_paragraph('支持多种格式', style='List Bullet')
    doc.add_paragraph('转换速度快', style='List Bullet')
    doc.add_paragraph('易于集成', style='List Bullet')
    
    # 保存文档
    output_path = '/tmp/comprehensive_test.docx'
    doc.save(output_path)
    
    print(f"\n✅ 测试文档创建成功！")
    print(f"📁 文件位置：{output_path}")
    print(f"📊 文件大小：{os.path.getsize(output_path) / 1024:.2f} KB")
    
    return output_path


if __name__ == '__main__':
    create_comprehensive_test_doc()
