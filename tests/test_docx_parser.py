"""
DOCX 解析器测试
"""

import pytest
import os
from docx import Document
from app.docx_parser import DocxParser, parse_docx, parse_docx_to_file


def create_test_docx(path: str):
    """创建测试用的 DOCX 文件"""
    doc = Document()
    
    # 添加标题
    doc.add_heading('主标题', level=1)
    doc.add_heading('二级标题', level=2)
    doc.add_heading('三级标题', level=3)
    
    # 添加段落
    doc.add_paragraph('这是一个普通段落。')
    
    # 添加带格式的文本
    p = doc.add_paragraph()
    p.add_run('这是').bold = True
    p.add_run('粗体文本').bold = True
    p.add_run('，这是').italic = True
    p.add_run('斜体文本').italic = True
    p.add_run('，这是').bold = True
    p.add_run('粗斜体').bold = True
    p.add_run('').italic = True
    
    # 添加另一个段落
    doc.add_paragraph('这是另一个段落，包含一些内容。')
    
    # 保存
    doc.save(path)


class TestDocxParser:
    """DOCX 解析器测试类"""
    
    def setup_method(self):
        """测试前准备"""
        self.test_docx_path = '/tmp/test.docx'
        self.test_md_path = '/tmp/test.md'
        create_test_docx(self.test_docx_path)
    
    def teardown_method(self):
        """测试后清理"""
        if os.path.exists(self.test_docx_path):
            os.remove(self.test_docx_path)
        if os.path.exists(self.test_md_path):
            os.remove(self.test_md_path)
    
    def test_parse_headings(self):
        """测试标题解析"""
        parser = DocxParser(self.test_docx_path)
        md = parser.parse()
        
        assert '# 主标题' in md
        assert '## 二级标题' in md
        assert '### 三级标题' in md
    
    def test_parse_paragraphs(self):
        """测试段落解析"""
        parser = DocxParser(self.test_docx_path)
        md = parser.parse()
        
        assert '这是一个普通段落。' in md
        assert '这是另一个段落' in md
    
    def test_parse_bold(self):
        """测试粗体解析"""
        parser = DocxParser(self.test_docx_path)
        md = parser.parse()
        
        assert '**这是**' in md or '**粗体文本**' in md
    
    def test_parse_italic(self):
        """测试斜体解析"""
        parser = DocxParser(self.test_docx_path)
        md = parser.parse()
        
        assert '*斜体文本*' in md or '*，这是*' in md
    
    def test_parse_to_file(self):
        """测试保存到文件"""
        parser = DocxParser(self.test_docx_path)
        output_path = parser.parse_to_file(self.test_md_path)
        
        assert output_path == self.test_md_path
        assert os.path.exists(self.test_md_path)
        
        with open(self.test_md_path, 'r', encoding='utf-8') as f:
            content = f.read()
            assert '# 主标题' in content
    
    def test_convenience_function(self):
        """测试便捷函数"""
        md = parse_docx(self.test_docx_path)
        
        assert isinstance(md, str)
        assert '# 主标题' in md
    
    def test_convenience_function_to_file(self):
        """测试便捷函数保存到文件"""
        output_path = parse_docx_to_file(self.test_docx_path, self.test_md_path)
        
        assert output_path == self.test_md_path
        assert os.path.exists(self.test_md_path)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
