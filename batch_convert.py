#!/usr/bin/env python3
"""
批量 DOCX 转 Markdown 工具 - 第三阶段
支持批量转换、进度显示、错误处理
"""

import os
import sys
import argparse
from pathlib import Path
from datetime import datetime

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.docx_parser import parse_docx_to_file


class BatchConverter:
    """批量转换器"""
    
    def __init__(self, input_dir: str, output_dir: str = None, 
                 generate_toc: bool = False, toc_max_level: int = 3,
                 extract_images: bool = False):
        """
        初始化批量转换器
        
        Args:
            input_dir: 输入目录（包含 DOCX 文件）
            output_dir: 输出目录（默认与输入目录相同）
            generate_toc: 是否生成目录
            toc_max_level: 目录最大级别
            extract_images: 是否提取图片
        """
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir) if output_dir else self.input_dir
        self.generate_toc = generate_toc
        self.toc_max_level = toc_max_level
        self.extract_images = extract_images
        
        # 统计信息
        self.success_count = 0
        self.fail_count = 0
        self.errors = []
    
    def find_docx_files(self) -> list:
        """查找所有 DOCX 文件"""
        docx_files = list(self.input_dir.glob('*.docx'))
        # 排除临时文件（~$ 开头）
        docx_files = [f for f in docx_files if not f.name.startswith('~$')]
        return sorted(docx_files)
    
    def convert(self, show_progress: bool = True) -> bool:
        """
        执行批量转换
        
        Args:
            show_progress: 是否显示进度
            
        Returns:
            是否全部成功
        """
        docx_files = self.find_docx_files()
        
        if not docx_files:
            print(f"⚠️  在 {self.input_dir} 中未找到 DOCX 文件")
            return True
        
        total = len(docx_files)
        print(f"📁 找到 {total} 个 DOCX 文件")
        print(f"📂 输出目录：{self.output_dir}")
        print(f"⚙️  选项：目录={self.generate_toc}, 图片={self.extract_images}")
        print("="*70)
        
        # 确保输出目录存在
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # 创建 images 目录（如果需要提取图片）
        if self.extract_images:
            images_dir = self.output_dir / 'images'
            images_dir.mkdir(exist_ok=True)
        
        # 转换每个文件
        for i, docx_file in enumerate(docx_files, 1):
            if show_progress:
                print(f"\n[{i}/{total}] 处理：{docx_file.name}")
            
            try:
                # 确定输出路径
                output_file = self.output_dir / docx_file.with_suffix('.md').name
                
                # 确定图片目录
                images_dir = None
                if self.extract_images:
                    images_dir = str(self.output_dir / 'images' / docx_file.stem)
                    Path(images_dir).mkdir(exist_ok=True)
                
                # 执行转换
                start_time = datetime.now()
                parse_docx_to_file(
                    str(docx_file),
                    str(output_file),
                    extract_images=self.extract_images,
                    generate_toc=self.generate_toc,
                    toc_max_level=self.toc_max_level
                )
                end_time = datetime.now()
                
                duration = (end_time - start_time).total_seconds()
                
                if show_progress:
                    file_size = output_file.stat().st_size
                    print(f"  ✅ 成功 → {output_file.name} ({file_size/1024:.1f} KB, {duration:.2f}s)")
                
                self.success_count += 1
                
            except Exception as e:
                if show_progress:
                    print(f"  ❌ 失败：{e}")
                
                self.fail_count += 1
                self.errors.append({
                    'file': str(docx_file),
                    'error': str(e)
                })
        
        # 打印总结
        self._print_summary()
        
        return self.fail_count == 0
    
    def _print_summary(self):
        """打印转换总结"""
        print("\n" + "="*70)
        print("📊 转换总结")
        print("="*70)
        print(f"✅ 成功：{self.success_count} 个文件")
        print(f"❌ 失败：{self.fail_count} 个文件")
        
        if self.errors:
            print("\n⚠️  错误详情:")
            for err in self.errors:
                print(f"  - {err['file']}: {err['error']}")
        
        if self.fail_count == 0:
            print(f"\n🎉 全部转换成功！")
        else:
            print(f"\n⚠️  部分文件转换失败，请检查错误信息")


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description='批量 DOCX 转 Markdown 工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 基本用法
  python batch_convert.py ./docs
  
  # 指定输出目录
  python batch_convert.py ./docs -o ./output
  
  # 生成目录（H1-H3）
  python batch_convert.py ./docs --toc
  
  # 提取图片
  python batch_convert.py ./docs --images
  
  # 完整选项
  python batch_convert.py ./docs -o ./output --toc --toc-level 2 --images
        """
    )
    
    parser.add_argument('input_dir', help='输入目录（包含 DOCX 文件）')
    parser.add_argument('-o', '--output', dest='output_dir', help='输出目录（默认与输入目录相同）')
    parser.add_argument('--toc', action='store_true', help='自动生成目录')
    parser.add_argument('--toc-level', type=int, default=3, dest='toc_level',
                       help='目录最大标题级别（默认 3）')
    parser.add_argument('--images', action='store_true', help='提取图片')
    parser.add_argument('-q', '--quiet', action='store_true', help='安静模式（不显示进度）')
    
    args = parser.parse_args()
    
    # 验证输入目录
    if not os.path.isdir(args.input_dir):
        print(f"❌ 错误：输入目录不存在 - {args.input_dir}")
        sys.exit(1)
    
    # 创建转换器并执行
    converter = BatchConverter(
        input_dir=args.input_dir,
        output_dir=args.output_dir,
        generate_toc=args.toc,
        toc_max_level=args.toc_level,
        extract_images=args.images
    )
    
    success = converter.convert(show_progress=not args.quiet)
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
