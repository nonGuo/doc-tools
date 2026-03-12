"""
XMind 思维导图生成器
支持树状结构，预留样式扩展能力
"""

import xmind
import os
import tempfile
from typing import Optional, Dict, Any, List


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
    
    def add_child(self, parent: Any, title: str, 
                  style: Optional[Dict[str, Any]] = None,
                  note: Optional[str] = None) -> Any:
        """
        添加子主题
        
        Args:
            parent: 父主题节点
            title: 子主题标题
            style: 样式配置（预留，后续扩展）
                     支持：fillColor, fontColor, fontSize, borderWidth 等
            note: 备注信息
            
        Returns:
            新创建的子主题节点
        """
        child = parent.addSubTopic()
        child.setTitle(title)
        
        # 添加备注（如果提供）
        if note:
            child.addNote(note)
        
        # 样式处理（预留扩展）
        if style:
            self._apply_style(child, style)
        
        return child
    
    def _apply_style(self, topic: Any, style: Dict[str, Any]):
        """
        应用样式到主题
        
        Args:
            topic: XMind 主题对象
            style: 样式字典
        """
        # TODO: 后续实现具体样式应用
        # 预留接口，支持：
        # - fillColor: 填充颜色
        # - fontColor: 字体颜色
        # - fontSize: 字体大小
        # - borderWidth: 边框宽度
        # - borderColor: 边框颜色
        pass
    
    def build_from_tree(self, tree: Dict[str, Any]) -> 'XMindGenerator':
        """
        从树状结构构建思维导图
        
        Args:
            tree: 树状数据结构
                  {
                      "title": "中心主题",
                      "style": {...},  # 可选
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
        
        if tree.get("style"):
            self._apply_style(self.root_topic, tree["style"])
        
        # 递归添加子主题
        if "children" in tree:
            self._add_children(self.root_topic, tree["children"])
        
        return self
    
    def _add_children(self, parent: Any, children: List[Dict[str, Any]]):
        """递归添加子主题"""
        for child_data in children:
            child = self.add_child(
                parent=parent,
                title=child_data.get("title", "无标题"),
                style=child_data.get("style"),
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
