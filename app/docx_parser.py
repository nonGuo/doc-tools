"""
DOCX 转 Markdown 解析器 - 第二阶段
增强功能：标题、段落、粗体、斜体、表格、列表、图片、超链接
"""

from docx import Document
from docx.oxml.ns import qn
from typing import Optional, List
import re
import os
import base64


class DocxParser:
    """DOCX 文档解析器"""
    
    def __init__(self, file_path: str, extract_images: bool = False, images_dir: str = None,
                 generate_toc: bool = False, toc_max_level: int = 3):
        """
        初始化解析器
        
        Args:
            file_path: docx 文件路径
            extract_images: 是否提取图片
            images_dir: 图片保存目录（默认在文件同级的 images 文件夹）
            generate_toc: 是否自动生成目录
            toc_max_level: 目录最大标题级别（默认 3，即 H1-H3）
        """
        self.file_path = file_path
        self.doc = Document(file_path)
        self.extract_images = extract_images
        self.images_dir = images_dir
        self.generate_toc = generate_toc
        self.toc_max_level = toc_max_level
        
        if extract_images and not images_dir:
            # 默认保存到文件同级的 images 目录
            base_dir = os.path.dirname(file_path)
            self.images_dir = os.path.join(base_dir, 'images')
            os.makedirs(self.images_dir, exist_ok=True)
        
        self.image_counter = 0
        self.headings = []  # 存储标题用于生成目录
    
    def parse(self) -> str:
        """
        解析文档并返回 Markdown 格式
        
        重要：按照文档自然顺序处理（段落和表格交错），
        确保表格保留在原来的章节位置，不会移动到其他章节。
        
        Returns:
            Markdown 格式的字符串
        """
        markdown_lines = []
        self.headings = []  # 重置标题列表
        
        # 第一遍：收集所有标题（用于生成目录）
        if self.generate_toc:
            self._collect_headings()
        
        # 第二遍：生成目录
        if self.generate_toc and self.headings:
            markdown_lines.append(self._generate_toc())
            markdown_lines.append("")  # 目录后空行
        
        # 第三遍：按照文档 XML 顺序遍历所有块级元素（段落和表格）
        # 这样可以保证表格保留在原来的位置，不会移动到其他章节
        body = self.doc._element.body
        
        for child in body.iterchildren():
            tag_name = child.tag.split('}')[-1] if '}' in child.tag else child.tag
            
            if tag_name == 'p':  # 段落
                # 找到对应的 paragraph 对象
                for para in self.doc.paragraphs:
                    if para._element is child:
                        md_line = self._parse_paragraph(para)
                        if md_line:
                            markdown_lines.append(md_line)
                        break
            
            elif tag_name == 'tbl':  # 表格
                # 找到对应的 table 对象
                for table in self.doc.tables:
                    if table._element is child:
                        markdown_lines.append("")
                        md_table = self._parse_table(table)
                        markdown_lines.append(md_table)
                        markdown_lines.append("")
                        break
        
        return "\n".join(markdown_lines)
    
    def _parse_paragraph(self, paragraph) -> str:
        """
        解析段落
        
        Args:
            paragraph: docx 段落对象
            
        Returns:
            Markdown 格式的段落
        """
        text = paragraph.text.strip()
        if not text:
            # 检查是否有图片（即使段落文本为空）
            runs = paragraph.runs
            has_image = False
            for run in runs:
                images = self._extract_images_from_run(run)
                if images:
                    has_image = True
                    break
            
            if has_image:
                return self._parse_inline_formats(paragraph)
            return ""
        
        # 检查是否为列表
        list_info = self._is_list_item(paragraph)
        if list_info:
            list_type, level = list_info
            return self._parse_list_item(paragraph, list_type, level)
        
        # 检查标题级别
        heading_level = self._get_heading_level(paragraph)
        
        if heading_level:
            # 转换标题
            prefix = "#" * heading_level
            content = self._parse_inline_formats(paragraph)
            return f"{prefix} {content}"
        else:
            # 普通段落，处理内联格式
            return self._parse_inline_formats(paragraph)
    
    def _is_list_item(self, paragraph) -> Optional[tuple]:
        """
        检查段落是否为列表项
        
        Args:
            paragraph: docx 段落对象
            
        Returns:
            (list_type, level) 或 None
            list_type: 'bullet' 或 'numbered'
            level: 缩进级别 (0-based)
        """
        style_name = paragraph.style.name if paragraph.style else ""
        
        # 检查列表样式
        if 'List Bullet' in style_name or ('列表' in style_name and 'Bullet' in style_name):
            level = self._get_list_level(paragraph)
            return ('bullet', level)
        
        if 'List Number' in style_name or 'List Paragraph' in style_name:
            level = self._get_list_level(paragraph)
            return ('numbered', level)
        
        # 检查编号格式（1. 2. 3. 或 - • ● 等）
        if paragraph.runs:
            first_run_text = paragraph.runs[0].text.strip() if paragraph.runs else ""
            
            # 数字编号：1. 2. 3.
            if re.match(r'^\d+[\.\)]\s', first_run_text):
                level = self._get_list_level(paragraph)
                return ('numbered', level)
            
            # 项目符号：- • ● ○ ■
            if re.match(r'^[-•●○■▪▫]\s', first_run_text):
                level = self._get_list_level(paragraph)
                return ('bullet', level)
        
        return None
    
    def _get_list_level(self, paragraph) -> int:
        """
        获取列表的缩进级别
        
        Args:
            paragraph: docx 段落对象
            
        Returns:
            级别 (0-based)
        """
        # 通过左缩进判断级别
        if paragraph.paragraph_format and paragraph.paragraph_format.left_indent:
            indent = paragraph.paragraph_format.left_indent.pt
            # 假设每级缩进 36pt (0.5 英寸)
            return int(indent / 36)
        return 0
    
    def _parse_list_item(self, paragraph, list_type: str, level: int) -> str:
        """
        解析列表项
        
        Args:
            paragraph: docx 段落对象
            list_type: 'bullet' 或 'numbered'
            level: 缩进级别
            
        Returns:
            Markdown 格式的列表项
        """
        indent = "  " * level  # 每级 2 个空格缩进
        content = self._parse_inline_formats(paragraph)
        
        # 移除原有的编号或项目符号
        content = re.sub(r'^\d+[\.\)]\s*', '', content)
        content = re.sub(r'^[-•●○■▪▫]\s*', '', content)
        
        if list_type == 'bullet':
            return f"{indent}- {content}"
        else:
            # 有序列表（实际编号由 Markdown 渲染器处理）
            return f"{indent}1. {content}"
    
    def _collect_headings(self):
        """
        收集文档中的所有标题（用于生成目录）
        """
        self.headings = []
        
        for para in self.doc.paragraphs:
            level = self._get_heading_level(para)
            if level and level <= self.toc_max_level:
                # 获取标题文本（去除格式标记）
                text = para.text.strip()
                if text:
                    self.headings.append({
                        'level': level,
                        'text': text,
                        'anchor': self._generate_anchor(text)
                    })
    
    def _generate_anchor(self, text: str) -> str:
        """
        生成标题锚点（用于目录链接）
        
        Args:
            text: 标题文本
            
        Returns:
            锚点字符串
        """
        # 转换为小写，替换空格为连字符，移除特殊字符
        anchor = text.lower()
        anchor = re.sub(r'[^\w\s\u4e00-\u9fff-]', '', anchor)  # 保留中文、字母、数字、连字符
        anchor = re.sub(r'\s+', '-', anchor.strip())
        return anchor
    
    def _generate_toc(self) -> str:
        """
        生成 Markdown 目录
        
        Returns:
            目录的 Markdown 字符串
        """
        if not self.headings:
            return ""
        
        toc_lines = []
        toc_lines.append("## 目录")
        toc_lines.append("")
        
        for heading in self.headings:
            level = heading['level']
            text = heading['text']
            anchor = heading['anchor']
            
            # 缩进：每级 2 个空格
            indent = "  " * (level - 1)
            toc_lines.append(f"{indent}- [{text}](#{anchor})")
        
        return "\n".join(toc_lines)
    
    def _get_heading_level(self, paragraph) -> Optional[int]:
        """
        获取段落的标题级别
        
        Args:
            paragraph: docx 段落对象
            
        Returns:
            标题级别 (1-6)，如果不是标题则返回 None
        """
        style_name = paragraph.style.name if paragraph.style else ""
        
        # 匹配 Heading 1, Heading 2, ... 或 标题 1, 标题 2, ...
        match = re.match(r'(?:Heading|标题)\s*(\d+)', style_name, re.IGNORECASE)
        if match:
            level = int(match.group(1))
            return level if 1 <= level <= 6 else None
        
        return None
    
    def _parse_inline_formats(self, paragraph) -> str:
        """
        解析段落中的内联格式（粗体、斜体、超链接、图片）
        
        Args:
            paragraph: docx 段落对象
            
        Returns:
            包含 Markdown 格式的文本
        """
        result = []
        
        for run in paragraph.runs:
            text = run.text
            if not text:
                # 检查是否有图片
                images = self._extract_images_from_run(run)
                for img_path in images:
                    result.append(f"![图片]({img_path})")
                continue
            
            # 检查超链接
            if run._element.xpath('.//a:hyperlink'):
                # 获取超链接地址
                hyperlink_id = run._element.xpath('.//a:hyperlink/@r:id')
                if hyperlink_id:
                    rel_id = hyperlink_id[0]
                    # 查找关系
                    for rel in self.doc.part.rels.values():
                        if rel.rel_id == rel_id:
                            url = rel.target_ref
                            text = f"[{text}]({url})"
                            break
            
            # 应用格式
            is_bold = run.bold
            is_italic = run.italic
            
            if is_bold and is_italic:
                text = f"***{text}***"
            elif is_bold:
                text = f"**{text}**"
            elif is_italic:
                text = f"*{text}*"
            
            result.append(text)
        
        return "".join(result)
    
    def _extract_images_from_run(self, run) -> List[str]:
        """
        从 run 中提取图片
        
        Args:
            run: docx run 对象
            
        Returns:
            图片路径列表
        """
        images = []
        
        # 查找图片元素
        drawing_elements = run._element.xpath('.//a:blip')
        
        for blip in drawing_elements:
            embed_id = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
            if embed_id:
                try:
                    # 获取图片数据
                    image_part = self.doc.part.related_parts.get(embed_id)
                    if image_part and hasattr(image_part, 'image'):
                        image_data = image_part.image.blob
                        image_ext = image_part.image.ext
                        
                        if self.extract_images and self.images_dir:
                            # 保存图片到文件
                            self.image_counter += 1
                            image_filename = f"image_{self.image_counter}.{image_ext}"
                            image_path = os.path.join(self.images_dir, image_filename)
                            
                            with open(image_path, 'wb') as f:
                                f.write(image_data)
                            
                            # 返回相对路径（相对于输出文件）
                            images.append(f"images/{image_filename}")
                        else:
                            # 不提取，返回占位符
                            images.append(f"[图片 {self.image_counter + 1}]")
                except Exception as e:
                    # 图片提取失败，继续处理
                    pass
        
        return images
    
    def _parse_table(self, table) -> str:
        """
        解析表格为 Markdown 格式
        
        Args:
            table: docx 表格对象
            
        Returns:
            Markdown 格式的表格
        """
        if not table.rows:
            return ""
        
        markdown_rows = []
        
        # 处理表头
        header_row = table.rows[0]
        header_cells = []
        for cell in header_row.cells:
            cell_text = cell.text.strip().replace('\n', ' ')
            # 处理单元格内的格式
            cell_text = self._parse_table_cell(cell)
            header_cells.append(cell_text)
        
        markdown_rows.append("| " + " | ".join(header_cells) + " |")
        
        # 添加分隔线
        markdown_rows.append("| " + " | ".join(["---"] * len(header_cells)) + " |")
        
        # 处理数据行
        for row in table.rows[1:]:
            row_cells = []
            for cell in row.cells:
                cell_text = cell.text.strip().replace('\n', ' ')
                # 处理单元格内的格式
                cell_text = self._parse_table_cell(cell)
                row_cells.append(cell_text)
            
            markdown_rows.append("| " + " | ".join(row_cells) + " |")
        
        return "\n".join(markdown_rows)
    
    def _parse_table_cell(self, cell) -> str:
        """
        解析表格单元格内容（处理基本格式）
        
        Args:
            cell: docx 单元格对象
            
        Returns:
            处理后的文本
        """
        # 简单处理：获取纯文本
        # 如果需要支持单元格内的粗体/斜体，可以遍历 paragraphs 和 runs
        paragraphs = cell.paragraphs
        texts = []
        
        for para in paragraphs:
            para_text = para.text.strip()
            if para_text:
                # 简单处理粗体
                for run in para.runs:
                    if run.bold:
                        texts.append(f"**{run.text}**")
                    elif run.italic:
                        texts.append(f"*{run.text}*")
                    else:
                        texts.append(run.text)
        
        return "".join(texts) if texts else cell.text.strip()
    
    def parse_to_file(self, output_path: str) -> str:
        """
        解析并保存到文件
        
        Args:
            output_path: 输出文件路径
            
        Returns:
            输出文件路径
        """
        markdown_content = self.parse()
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        return output_path


def parse_docx(file_path: str, extract_images: bool = False, generate_toc: bool = False, 
               toc_max_level: int = 3) -> str:
    """
    便捷函数：解析 docx 文件并返回 Markdown
    
    Args:
        file_path: docx 文件路径
        extract_images: 是否提取图片
        generate_toc: 是否自动生成目录
        toc_max_level: 目录最大标题级别
        
    Returns:
        Markdown 格式的字符串
    """
    parser = DocxParser(file_path, extract_images=extract_images, 
                       generate_toc=generate_toc, toc_max_level=toc_max_level)
    return parser.parse()


def parse_docx_to_file(file_path: str, output_path: str, extract_images: bool = False,
                      generate_toc: bool = False, toc_max_level: int = 3) -> str:
    """
    便捷函数：解析 docx 文件并保存为 Markdown
    
    Args:
        file_path: docx 文件路径
        output_path: 输出文件路径
        extract_images: 是否提取图片
        generate_toc: 是否自动生成目录
        toc_max_level: 目录最大标题级别
        
    Returns:
        输出文件路径
    """
    parser = DocxParser(file_path, extract_images=extract_images,
                       generate_toc=generate_toc, toc_max_level=toc_max_level)
    return parser.parse_to_file(output_path)
