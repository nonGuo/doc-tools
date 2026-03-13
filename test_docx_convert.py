#!/usr/bin/env python3
"""
DOCX 转 Markdown 命令行工具 - 测试用
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.docx_parser import parse_docx, parse_docx_to_file


def main():
    if len(sys.argv) < 2:
        print("用法：python test_docx_convert.py <input.docx> [output.md]")
        print("\n示例:")
        print("  python test_docx_convert.py document.docx")
        print("  python test_docx_convert.py document.docx output.md")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    if not os.path.exists(input_path):
        print(f"错误：文件不存在 - {input_path}")
        sys.exit(1)
    
    print(f"📄 正在解析：{input_path}")
    
    try:
        if output_path:
            # 保存到文件
            result_path = parse_docx_to_file(input_path, output_path)
            print(f"✅ 转换成功！")
            print(f"📁 输出文件：{result_path}")
        else:
            # 输出到控制台
            markdown_content = parse_docx(input_path)
            print("\n" + "="*50)
            print("Markdown 内容:")
            print("="*50 + "\n")
            print(markdown_content)
            print("\n" + "="*50)
    
    except Exception as e:
        print(f"❌ 错误：{e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
