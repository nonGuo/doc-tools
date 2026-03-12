"""
XMind 思维导图解析器
将 XMind 文件解析为标准树状结构
"""

import xmind
import os
from typing import Dict, Any, List, Optional


class XMindParser:
    """XMind 文档解析器"""
    
    def parse(self, filepath: str) -> Dict[str, Any]:
        """
        解析 XMind 文件为树状结构
        
        Args:
            filepath: XMind 文件路径
            
        Returns:
            树状数据结构
            {
                "title": "中心主题",
                "note": "...",
                "style": {...},
                "children": [...]
            }
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"文件不存在：{filepath}")
        
        workbook = xmind.load(filepath)
        sheet = workbook.getPrimarySheet()
        
        # 获取根主题
        root_topic = sheet.getRootTopic()
        
        # 解析根主题
        tree = self._parse_topic(root_topic)
        
        # 使用工作表标题作为根标题（如果根主题无标题）
        if not tree.get("title"):
            tree["title"] = sheet.getTitle() or "思维导图"
        
        return tree
    
    def _parse_topic(self, topic: Any) -> Dict[str, Any]:
        """
        解析单个主题为字典结构
        
        Args:
            topic: XMind 主题对象
            
        Returns:
            主题字典
        """
        result = {}
        
        # 标题
        title = topic.getTitle()
        if title:
            result["title"] = title
        
        # 备注
        note = topic.getNote()
        if note:
            result["note"] = note
        
        # 样式（预留扩展）
        style = self._extract_style(topic)
        if style:
            result["style"] = style
        
        # 子主题
        subtopics = topic.getSubTopics()
        if subtopics:
            result["children"] = [
                self._parse_topic(subtopic) 
                for subtopic in subtopics
            ]
        
        return result
    
    def _extract_style(self, topic: Any) -> Dict[str, Any]:
        """
        提取主题样式
        
        Args:
            topic: XMind 主题对象
            
        Returns:
            样式字典
        """
        style = {}
        
        # TODO: 后续实现具体样式提取
        # 预留接口，支持提取：
        # - fillColor: 填充颜色
        # - fontColor: 字体颜色
        # - fontSize: 字体大小
        # - borderWidth: 边框宽度
        # - borderColor: 边框颜色
        
        return style
    
    def parse_to_json(self, filepath: str, indent: int = 2) -> str:
        """
        解析 XMind 文件为 JSON 字符串
        
        Args:
            filepath: XMind 文件路径
            indent: JSON 缩进空格数
            
        Returns:
            JSON 字符串
        """
        import json
        tree = self.parse(filepath)
        return json.dumps(tree, ensure_ascii=False, indent=indent)


def parse_xmind(filepath: str) -> Dict[str, Any]:
    """
    便捷函数：解析 XMind 文件为树状结构
    
    Args:
        filepath: XMind 文件路径
        
    Returns:
        树状数据结构
    """
    parser = XMindParser()
    return parser.parse(filepath)


def parse_xmind_to_json(filepath: str, indent: int = 2) -> str:
    """
    便捷函数：解析 XMind 文件为 JSON 字符串
    
    Args:
        filepath: XMind 文件路径
        indent: JSON 缩进空格数
        
    Returns:
        JSON 字符串
    """
    parser = XMindParser()
    return parser.parse_to_json(filepath, indent)
