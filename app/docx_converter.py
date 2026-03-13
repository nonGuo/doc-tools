"""
DOCX 转 Markdown 转换器 - 支持自定义模板
第三阶段功能
"""

from typing import Dict, Optional, Callable
from .docx_parser import DocxParser


class ConverterTemplate:
    """转换模板"""
    
    def __init__(self, name: str):
        self.name = name
        self.options: Dict = {}
    
    def set_option(self, key: str, value):
        """设置模板选项"""
        self.options[key] = value
        return self
    
    def get_option(self, key: str, default=None):
        """获取模板选项"""
        return self.options.get(key, default)


# 预定义模板
TEMPLATES = {}


def register_template(name: str):
    """注册模板装饰器"""
    def decorator(func: Callable) -> ConverterTemplate:
        template = func()
        template.name = name
        TEMPLATES[name] = template
        return template
    return decorator


@register_template('default')
def default_template() -> ConverterTemplate:
    """默认模板"""
    template = ConverterTemplate('default')
    template.set_option('generate_toc', False)
    template.set_option('toc_max_level', 3)
    template.set_option('extract_images', False)
    template.set_option('heading_style', 'atx')  # atx: # 标题，setext: 下划线式
    return template


@register_template('github')
def github_template() -> ConverterTemplate:
    """GitHub 风格模板"""
    template = ConverterTemplate('github')
    template.set_option('generate_toc', False)  # GitHub 不支持自动 TOC
    template.set_option('toc_max_level', 3)
    template.set_option('extract_images', True)
    template.set_option('heading_style', 'atx')
    return template


@register_template('docs')
def docs_template() -> ConverterTemplate:
    """文档模板（带目录）"""
    template = ConverterTemplate('docs')
    template.set_option('generate_toc', True)
    template.set_option('toc_max_level', 3)
    template.set_option('extract_images', True)
    template.set_option('heading_style', 'atx')
    return template


@register_template('blog')
def blog_template() -> ConverterTemplate:
    """博客模板"""
    template = ConverterTemplate('blog')
    template.set_option('generate_toc', True)
    template.set_option('toc_max_level', 2)  # 博客通常只需要 H1-H2
    template.set_option('extract_images', True)
    template.set_option('heading_style', 'atx')
    return template


@register_template('minimal')
def minimal_template() -> ConverterTemplate:
    """极简模板"""
    template = ConverterTemplate('minimal')
    template.set_option('generate_toc', False)
    template.set_option('toc_max_level', 1)
    template.set_option('extract_images', False)
    template.set_option('heading_style', 'atx')
    return template


def get_template(name: str) -> Optional[ConverterTemplate]:
    """获取模板"""
    return TEMPLATES.get(name)


def list_templates() -> list:
    """列出所有可用模板"""
    return list(TEMPLATES.keys())


class TemplatedDocxConverter:
    """使用模板的 DOCX 转换器"""
    
    def __init__(self, template_name: str = 'default'):
        """
        初始化转换器
        
        Args:
            template_name: 模板名称
        """
        self.template = get_template(template_name)
        if not self.template:
            raise ValueError(f"未知模板：{template_name}，可用模板：{list_templates()}")
    
    def convert(self, file_path: str, output_path: str = None) -> str:
        """
        执行转换
        
        Args:
            file_path: DOCX 文件路径
            output_path: 输出路径（可选）
            
        Returns:
            Markdown 内容或输出路径
        """
        parser = DocxParser(
            file_path,
            extract_images=self.template.get_option('extract_images', False),
            generate_toc=self.template.get_option('generate_toc', False),
            toc_max_level=self.template.get_option('toc_max_level', 3)
        )
        
        if output_path:
            return parser.parse_to_file(output_path)
        else:
            return parser.parse()
    
    def customize(self, **kwargs):
        """
        自定义模板选项
        
        Args:
            **kwargs: 模板选项
            
        Returns:
            self
        """
        for key, value in kwargs.items():
            self.template.set_option(key, value)
        return self


# 便捷函数
def convert_with_template(file_path: str, template_name: str = 'default', 
                         output_path: str = None, **custom_options) -> str:
    """
    使用模板转换 DOCX 文件
    
    Args:
        file_path: DOCX 文件路径
        template_name: 模板名称
        output_path: 输出路径
        **custom_options: 自定义选项
        
    Returns:
        Markdown 内容或输出路径
    """
    converter = TemplatedDocxConverter(template_name)
    
    if custom_options:
        converter.customize(**custom_options)
    
    return converter.convert(file_path, output_path)
