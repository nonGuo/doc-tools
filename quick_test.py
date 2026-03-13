#!/usr/bin/env python3
"""
快速测试 DOCX 解析器
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from docx import Document
    from app.docx_parser import DocxParser, parse_docx
    
    print("✅ 模块导入成功！")
    
    # 创建测试文档
    test_path = '/tmp/test_docx.docx'
    print(f"\n📝 创建测试文档：{test_path}")
    
    doc = Document()
    doc.add_heading('主标题', level=1)
    doc.add_heading('二级标题', level=2)
    doc.add_heading('三级标题', level=3)
    doc.add_paragraph('这是一个普通段落。')
    
    p = doc.add_paragraph()
    p.add_run('这是').bold = False
    p.add_run('粗体').bold = True
    p.add_run('和').bold = False
    p.add_run('斜体').italic = True
    p.add_run('文本').bold = False
    
    doc.add_paragraph('这是另一个段落。')
    doc.save(test_path)
    
    print("✅ 测试文档创建成功！")
    
    # 测试解析
    print("\n🔄 开始解析...")
    parser = DocxParser(test_path)
    markdown = parser.parse()
    
    print("\n" + "="*60)
    print("📄 转换结果:")
    print("="*60)
    print(markdown)
    print("="*60)
    
    # 验证
    print("\n✅ 验证结果:")
    checks = [
        ('# 主标题', '# 主标题' in markdown),
        ('## 二级标题', '## 二级标题' in markdown),
        ('### 三级标题', '### 三级标题' in markdown),
        ('普通段落', '这是一个普通段落。' in markdown),
        ('**粗体**', '**粗体**' in markdown),
        ('*斜体*', '*斜体*' in markdown),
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
        print("\n⚠️  部分测试未通过")
    
    # 清理
    os.remove(test_path)
    print(f"\n🧹 已清理测试文件")
    
except ImportError as e:
    print(f"❌ 导入错误：{e}")
    print("\n请确保已安装依赖:")
    print("  pip install -r requirements.txt")
except Exception as e:
    print(f"❌ 错误：{e}")
    import traceback
    traceback.print_exc()
