"""
XMind 思维导图解析器
将 XMind 文件解析为标准树状结构
"""

import xmind
import os
from typing import Dict, Any, List, Optional
from app.color_utils import rgb_to_hex, FONT_WEIGHTS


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
        
        try:
            # 尝试获取样式信息
            # 注意：不同版本的 xmind 库 API 可能不同
            
            # ============== 颜色样式 ==============
            
            # 获取填充颜色
            fill_color = getattr(topic, 'getFillColor', lambda: None)()
            if fill_color:
                style["fillColor"] = self._normalize_color_value(fill_color)
            
            # 获取字体颜色
            font_color = getattr(topic, 'getFontColor', lambda: None)()
            if font_color:
                style["fontColor"] = self._normalize_color_value(font_color)
            
            # 获取边框颜色
            border_color = getattr(topic, 'getBorderColor', lambda: None)()
            if border_color:
                style["borderColor"] = self._normalize_color_value(border_color)
            
            # ============== 字体样式 ==============
            
            # 获取字体大小
            font_size = getattr(topic, 'getFontSize', lambda: None)()
            if font_size:
                style["fontSize"] = font_size
            
            # 获取字体粗细
            font_weight = getattr(topic, 'getFontWeight', lambda: None)()
            if font_weight:
                style["fontWeight"] = self._normalize_weight_value(font_weight)
            
            # 获取字体家族
            font_family = getattr(topic, 'getFontFamily', lambda: None)()
            if font_family:
                style["fontFamily"] = font_family
            
            # 获取字体风格
            font_style = getattr(topic, 'getFontStyle', lambda: None)()
            if font_style:
                style["fontStyle"] = font_style
            
            # ============== 文本样式 ==============
            
            # 获取文本对齐
            text_align = getattr(topic, 'getTextAlign', lambda: None)()
            if text_align:
                style["textAlign"] = text_align
            
            # ============== 边框样式 ==============
            
            # 获取边框宽度
            border_width = getattr(topic, 'getBorderWidth', lambda: None)()
            if border_width:
                style["borderWidth"] = border_width
                
        except Exception:
            # 如果无法提取样式，返回空字典
            pass
        
        return style
    
    def _normalize_weight_value(self, weight_value) -> str:
        """
        标准化字体粗细值
        
        Args:
            weight_value: 可能是数字或字符串
            
        Returns:
            预设名称 (normal/bold 等) 或数字
        """
        # 如果是数字，尝试匹配预设名称
        if isinstance(weight_value, (int, float)):
            weight = int(weight_value)
            # 反向查找预设名称
            for name, value in FONT_WEIGHTS.items():
                if value == weight:
                    return name
            return weight
        
        # 如果是字符串，直接返回
        return str(weight_value)
    
    def _normalize_color_value(self, color_value) -> str:
        """
        标准化颜色值为 #RRGGBB 格式
        
        Args:
            color_value: 可能是 RGB 元组、整数或其他格式
            
        Returns:
            #RRGGBB 格式字符串
        """
        if isinstance(color_value, str):
            return color_value if color_value.startswith('#') else f"#{color_value}"
        elif isinstance(color_value, (tuple, list)) and len(color_value) >= 3:
            return rgb_to_hex(int(color_value[0]), int(color_value[1]), int(color_value[2]))
        elif isinstance(color_value, int):
            # 如果是整数，尝试解析为 RGB
            r = (color_value >> 16) & 0xFF
            g = (color_value >> 8) & 0xFF
            b = color_value & 0xFF
            return rgb_to_hex(r, g, b)
        
        return "#000000"
    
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
