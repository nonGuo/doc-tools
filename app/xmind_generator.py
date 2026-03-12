"""
XMind 思维导图生成器
支持树状结构，支持自定义颜色样式
"""

import xmind
import os
import tempfile
from typing import Optional, Dict, Any, List
from app.color_utils import (
    normalize_color, 
    validate_style, 
    get_preset_style,
    get_font_family,
    get_font_size,
    get_font_weight
)


class XMindGenerator:
    """XMind 文档生成器"""
    
    def __init__(self):
        self.workbook = None
        self.root_topic = None
    
    def create(self, title: str = "思维导图") -> 'XMindGenerator':
        """
        创建新的 XMind 工作簿
        
        Args:
            title: 中心主题标题
            
        Returns:
            self
        """
        self.workbook = xmind.load(tempfile.mktemp(suffix='.xmind'))
        sheet = self.workbook.getPrimarySheet()
        sheet.setTitle(title)
        self.root_topic = sheet.getRootTopic()
        self.root_topic.setTitle(title)
        return self
    
    def _process_style(self, style: Any) -> Optional[Dict[str, Any]]:
        """
        处理样式，支持预设名称和色板引用
        
        Args:
            style: 样式配置（可以是字符串预设名或字典）
            
        Returns:
            处理后的样式字典
        """
        if not style:
            return None
        
        # 如果是字符串，视为预设样式名
        if isinstance(style, str):
            return get_preset_style(style)
        
        # 如果是字典，处理色板引用
        if isinstance(style, dict):
            result = {}
            for key, value in style.items():
                if isinstance(value, str) and value.startswith("palette:"):
                    # 解析色板引用：palette:business.primary
                    palette_ref = value[8:]  # 去掉 "palette:" 前缀
                    parts = palette_ref.split(".")
                    if len(parts) == 2:
                        palette_name, color_name = parts
                        from app.color_utils import get_palette
                        palette = get_palette(palette_name)
                        result[key] = palette.get(color_name, "#000000")
                    else:
                        result[key] = value
                else:
                    result[key] = value
            return result
        
        return style
    
    def add_child(self, parent: Any, title: str, 
                  style: Optional[Dict[str, Any]] = None,
                  note: Optional[str] = None) -> Any:
        """
        添加子主题
        
        Args:
            parent: 父主题节点
            title: 子主题标题
            style: 样式配置
                     支持：fillColor, fontColor, fontSize, borderWidth 等
                     也支持预设名称："highlight", "warning", "info", "success"
                     也支持色板引用："palette:business.primary"
            note: 备注信息
            
        Returns:
            新创建的子主题节点
        """
        child = parent.addSubTopic()
        child.setTitle(title)
        
        # 添加备注（如果提供）
        if note:
            child.addNote(note)
        
        # 样式处理（支持预设和色板）
        processed_style = self._process_style(style)
        if processed_style:
            self._apply_style(child, processed_style)
        
        return child
    
    def _apply_style(self, topic: Any, style: Dict[str, Any]):
        """
        应用样式到主题
        
        Args:
            topic: XMind 主题对象
            style: 样式字典
                  支持：
                  - 颜色：fillColor, fontColor, borderColor
                  - 字体：fontSize, fontWeight, fontFamily, fontStyle
                  - 边框：borderWidth
                  - 文本：textAlign
        """
        if not style:
            return
        
        # 验证样式
        is_valid, error = validate_style(style)
        if not is_valid:
            raise ValueError(f"样式无效：{error}")
        
        # ============== 颜色样式 ==============
        
        # 应用填充颜色
        if "fillColor" in style:
            color = normalize_color(style["fillColor"])
            try:
                topic.setStyle("fill-color", color)
            except Exception:
                pass
        
        # 应用字体颜色
        if "fontColor" in style:
            color = normalize_color(style["fontColor"])
            try:
                topic.setStyle("font-color", color)
            except Exception:
                pass
        
        # 应用边框颜色
        if "borderColor" in style:
            color = normalize_color(style["borderColor"])
            try:
                topic.setStyle("border-color", color)
            except Exception:
                pass
        
        # ============== 字体样式 ==============
        
        # 应用字体大小
        if "fontSize" in style:
            size = get_font_size(style["fontSize"])
            try:
                topic.setStyle("font-size", size)
            except Exception:
                pass
        
        # 应用字体粗细
        if "fontWeight" in style:
            weight = get_font_weight(style["fontWeight"])
            try:
                topic.setStyle("font-weight", weight)
            except Exception:
                pass
        
        # 应用字体家族
        if "fontFamily" in style:
            family = get_font_family(style["fontFamily"])
            try:
                topic.setStyle("font-family", family)
            except Exception:
                pass
        
        # 应用字体风格
        if "fontStyle" in style:
            try:
                topic.setStyle("font-style", style["fontStyle"])
            except Exception:
                pass
        
        # ============== 文本样式 ==============
        
        # 应用文本对齐
        if "textAlign" in style:
            try:
                topic.setStyle("text-align", style["textAlign"])
            except Exception:
                pass
        
        # ============== 边框样式 ==============
        
        # 应用边框宽度
        if "borderWidth" in style:
            try:
                topic.setStyle("border-width", int(style["borderWidth"]))
            except Exception:
                pass
    
    def build_from_tree(self, tree: Dict[str, Any]) -> 'XMindGenerator':
        """
        从树状结构构建思维导图
        
        Args:
            tree: 树状数据结构
                  {
                      "title": "中心主题",
                      "style": {...},  # 可选，支持预设名和色板引用
                      "note": "...",   # 可选
                      "children": [
                          {
                              "title": "子主题 1",
                              "children": [...]
                          }
                      ]
                  }
        
        Returns:
            self
        """
        self.create(title=tree.get("title", "思维导图"))
        
        if tree.get("note"):
            self.root_topic.addNote(tree["note"])
        
        # 处理并应用根主题样式
        root_style = self._process_style(tree.get("style"))
        if root_style:
            self._apply_style(self.root_topic, root_style)
        
        # 递归添加子主题
        if "children" in tree:
            self._add_children(self.root_topic, tree["children"])
        
        return self
    
    def _add_children(self, parent: Any, children: List[Dict[str, Any]]):
        """递归添加子主题"""
        for child_data in children:
            # 处理样式（支持预设和色板）
            style = self._process_style(child_data.get("style"))
            
            child = self.add_child(
                parent=parent,
                title=child_data.get("title", "无标题"),
                style=style,
                note=child_data.get("note")
            )
            
            # 递归处理子节点的子节点
            if "children" in child_data:
                self._add_children(child, child_data["children"])
    
    def save(self, filepath: str) -> str:
        """
        保存 XMind 文件
        
        Args:
            filepath: 保存路径
            
        Returns:
            实际保存的路径
        """
        xmind.save(self.workbook, filepath)
        return filepath
    
    def save_to_temp(self) -> str:
        """
        保存到临时文件
        
        Returns:
            临时文件路径
        """
        filepath = tempfile.mktemp(suffix='.xmind')
        return self.save(filepath)


def generate_xmind(tree: Dict[str, Any], output_path: Optional[str] = None) -> str:
    """
    便捷函数：从树状结构生成 XMind 文件
    
    Args:
        tree: 树状数据结构
        output_path: 输出路径（可选，不提供则保存到临时文件）
        
    Returns:
        生成的文件路径
    """
    generator = XMindGenerator()
    generator.build_from_tree(tree)
    
    if output_path:
        return generator.save(output_path)
    else:
        return generator.save_to_temp()
