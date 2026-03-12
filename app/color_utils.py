"""
颜色工具模块
支持多种颜色格式转换和预设色板
"""

import re
from typing import Optional, Tuple, Dict, List


# ============== 预设色板 ==============

# 基础色
BASIC_COLORS = {
    "red": "#FF0000",
    "green": "#00FF00",
    "blue": "#0000FF",
    "yellow": "#FFFF00",
    "cyan": "#00FFFF",
    "magenta": "#FF00FF",
    "black": "#000000",
    "white": "#FFFFFF",
    "gray": "#808080",
    "grey": "#808080",
    "orange": "#FFA500",
    "purple": "#800080",
    "pink": "#FFC0CB",
    "brown": "#A52A2A",
}

# 商务主题色板
BUSINESS_PALETTE = {
    "primary": "#2E86AB",
    "secondary": "#A23B72",
    "accent": "#F18F01",
    "background": "#F7F7F7",
    "text": "#333333",
    "light": "#E8E8E8",
    "dark": "#1A1A1A",
}

# 清新主题色板
FRESH_PALETTE = {
    "primary": "#7FB069",
    "secondary": "#FFD93D",
    "accent": "#FF6B6B",
    "background": "#F7FFF7",
    "text": "#2D3436",
    "light": "#E3FCEF",
    "dark": "#1B4332",
}

# 深色主题色板
DARK_PALETTE = {
    "primary": "#BB86FC",
    "secondary": "#03DAC6",
    "accent": "#CF6679",
    "background": "#121212",
    "text": "#FFFFFF",
    "light": "#2C2C2C",
    "dark": "#000000",
}

# 思维导图常用节点颜色
NODE_COLORS = [
    "#FF6B6B",  # 珊瑚红
    "#4ECDC4",  # 青绿
    "#45B7D1",  # 天蓝
    "#FFA07A",  # 浅橙
    "#98D8C8",  # 薄荷绿
    "#F7DC6F",  # 柠檬黄
    "#BB8FCE",  # 淡紫
    "#F1948A",  # 粉红
    "#82E0AA",  # 浅绿
    "#85C1E2",  # 浅蓝
]


# ============== 颜色格式转换 ==============

def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """
    十六进制颜色转 RGB
    
    Args:
        hex_color: #RRGGBB 或 #RRGGBBAA 格式
        
    Returns:
        (R, G, B) 元组
    """
    hex_color = hex_color.lstrip('#')
    
    # 处理带透明度的情况
    if len(hex_color) == 8:
        hex_color = hex_color[:6]
    elif len(hex_color) == 4:
        hex_color = hex_color[:3]
        hex_color = ''.join([c * 2 for c in hex_color])
    elif len(hex_color) == 3:
        hex_color = ''.join([c * 2 for c in hex_color])
    
    if len(hex_color) != 6:
        raise ValueError(f"无效的十六进制颜色：{hex_color}")
    
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """
    RGB 转十六进制颜色
    
    Args:
        r: 红色值 (0-255)
        g: 绿色值 (0-255)
        b: 蓝色值 (0-255)
        
    Returns:
        #RRGGBB 格式
    """
    return "#{:02X}{:02X}{:02X}".format(
        max(0, min(255, r)),
        max(0, min(255, g)),
        max(0, min(255, b))
    )


def normalize_color(color: str) -> str:
    """
    标准化颜色为 #RRGGBB 格式
    
    支持输入格式：
    - #RRGGBB
    - #RGB
    - 颜色名称 (red, blue 等)
    - rgb(r, g, b)
    - rgba(r, g, b, a)
    
    Args:
        color: 任意支持的颜色格式
        
    Returns:
        #RRGGBB 格式
    """
    if not color:
        return "#000000"
    
    color = str(color).strip()
    
    # 颜色名称
    if color.lower() in BASIC_COLORS:
        return BASIC_COLORS[color.lower()]
    
    # RGB/RGBA 格式
    rgb_match = re.match(r'rgba?\s*\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)', color)
    if rgb_match:
        r, g, b = map(int, rgb_match.groups())
        return rgb_to_hex(r, g, b)
    
    # 十六进制格式
    if color.startswith('#'):
        hex_color = color.lstrip('#')
        
        # #RGB -> #RRGGBB
        if len(hex_color) == 3:
            hex_color = ''.join([c * 2 for c in hex_color])
        # #RRGGBBAA -> #RRGGBB
        elif len(hex_color) == 8:
            hex_color = hex_color[:6]
        # #RGBA -> #RRGGBB
        elif len(hex_color) == 4:
            hex_color = ''.join([c * 2 for c in hex_color[:3]])
        
        if len(hex_color) == 6:
            return '#' + hex_color.upper()
    
    # 默认返回黑色
    return "#000000"


def lighten_color(hex_color: str, factor: float = 0.1) -> str:
    """
    调亮颜色
    
    Args:
        hex_color: #RRGGBB 格式
        factor: 调亮因子 (0-1)
        
    Returns:
        调亮后的颜色
    """
    r, g, b = hex_to_rgb(hex_color)
    r = int(r + (255 - r) * factor)
    g = int(g + (255 - g) * factor)
    b = int(b + (255 - b) * factor)
    return rgb_to_hex(r, g, b)


def darken_color(hex_color: str, factor: float = 0.1) -> str:
    """
    调暗颜色
    
    Args:
        hex_color: #RRGGBB 格式
        factor: 调暗因子 (0-1)
        
    Returns:
        调暗后的颜色
    """
    r, g, b = hex_to_rgb(hex_color)
    r = int(r * (1 - factor))
    g = int(g * (1 - factor))
    b = int(b * (1 - factor))
    return rgb_to_hex(r, g, b)


# ============== 样式验证 ==============

def validate_style(style: Dict) -> Tuple[bool, Optional[str]]:
    """
    验证样式字典
    
    Args:
        style: 样式字典
        
    Returns:
        (是否有效，错误信息)
    """
    if not style:
        return True, None
    
    color_fields = ["fillColor", "fontColor", "borderColor"]
    
    for field in color_fields:
        if field in style:
            try:
                normalize_color(style[field])
            except Exception as e:
                return False, f"{field} 颜色格式无效：{e}"
    
    # 验证字体大小
    if "fontSize" in style:
        try:
            size = int(style["fontSize"])
            if size < 8 or size > 72:
                return False, "fontSize 必须在 8-72 之间"
        except (ValueError, TypeError):
            return False, "fontSize 必须是整数"
    
    # 验证边框宽度
    if "borderWidth" in style:
        try:
            width = int(style["borderWidth"])
            if width < 0 or width > 20:
                return False, "borderWidth 必须在 0-20 之间"
        except (ValueError, TypeError):
            return False, "borderWidth 必须是整数"
    
    return True, None


# ============== 预设样式模板 ==============

def get_preset_style(name: str) -> Dict:
    """
    获取预设样式模板
    
    Args:
        name: 预设名称
        
    Returns:
        样式字典
    """
    presets = {
        "default": {
            "fillColor": "#FFFFFF",
            "fontColor": "#333333",
            "borderColor": "#CCCCCC",
            "borderWidth": 1,
            "fontSize": 12
        },
        "highlight": {
            "fillColor": "#FFD700",
            "fontColor": "#000000",
            "borderColor": "#FFA500",
            "borderWidth": 2,
            "fontSize": 14
        },
        "warning": {
            "fillColor": "#FF6B6B",
            "fontColor": "#FFFFFF",
            "borderColor": "#CC5555",
            "borderWidth": 2,
            "fontSize": 12
        },
        "info": {
            "fillColor": "#4ECDC4",
            "fontColor": "#FFFFFF",
            "borderColor": "#3DBDB5",
            "borderWidth": 2,
            "fontSize": 12
        },
        "success": {
            "fillColor": "#98D8C8",
            "fontColor": "#1B4332",
            "borderColor": "#7FC8B8",
            "borderWidth": 2,
            "fontSize": 12
        },
    }
    
    return presets.get(name, presets["default"])


def get_palette(name: str) -> Dict[str, str]:
    """
    获取预设色板
    
    Args:
        name: 色板名称
        
    Returns:
        色板字典
    """
    palettes = {
        "business": BUSINESS_PALETTE,
        "fresh": FRESH_PALETTE,
        "dark": DARK_PALETTE,
        "basic": BASIC_COLORS,
    }
    
    return palettes.get(name, BUSINESS_PALETTE)
