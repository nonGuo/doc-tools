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
    
    # 验证字体粗细
    if "fontWeight" in style:
        weight = style["fontWeight"]
        valid_weights = ["normal", "bold", "bolder", "lighter", 100, 200, 300, 400, 500, 600, 700, 800, 900]
        if weight not in valid_weights and not (isinstance(weight, int) and 100 <= weight <= 900):
            return False, f"fontWeight 必须是 normal/bold/bolder/lighter 或 100-900 的数字"
    
    # 验证字体家族
    if "fontFamily" in style:
        if not isinstance(style["fontFamily"], str):
            return False, "fontFamily 必须是字符串"
    
    # 验证字体风格
    if "fontStyle" in style:
        if style["fontStyle"] not in ["normal", "italic", "oblique"]:
            return False, "fontStyle 必须是 normal/italic/oblique"
    
    # 验证文本对齐
    if "textAlign" in style:
        if style["textAlign"] not in ["left", "center", "right", "justify"]:
            return False, "textAlign 必须是 left/center/right/justify"
    
    # 验证边框宽度
    if "borderWidth" in style:
        try:
            width = int(style["borderWidth"])
            if width < 0 or width > 20:
                return False, "borderWidth 必须在 0-20 之间"
        except (ValueError, TypeError):
            return False, "borderWidth 必须是整数"
    
    return True, None


# ============== 字体相关预设 ==============

# 字体家族预设
FONT_FAMILIES = {
    "default": "Arial, Helvetica, sans-serif",
    "serif": "Georgia, 'Times New Roman', serif",
    "sans": "Arial, 'Helvetica Neue', sans-serif",
    "mono": "'Courier New', Courier, monospace",
    "handwriting": "'Comic Sans MS', cursive",
    "chinese": "'Microsoft YaHei', 'SimHei', sans-serif",
    "english": "Arial, Helvetica, sans-serif",
}

# 字号预设 (单位：pt)
FONT_SIZES = {
    "xs": 10,
    "sm": 12,
    "md": 14,
    "lg": 16,
    "xl": 18,
    "xxl": 24,
    "title": 28,
    "heading": 32,
}

# 字体粗细预设
FONT_WEIGHTS = {
    "thin": 100,
    "light": 300,
    "normal": 400,
    "regular": 400,
    "medium": 500,
    "semibold": 600,
    "bold": 700,
    "extrabold": 800,
    "black": 900,
}

# 文本对齐预设
TEXT_ALIGNS = ["left", "center", "right", "justify"]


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
            "fontSize": 12,
            "fontWeight": "normal"
        },
        "highlight": {
            "fillColor": "#FFD700",
            "fontColor": "#000000",
            "borderColor": "#FFA500",
            "borderWidth": 2,
            "fontSize": 16,
            "fontWeight": "bold"
        },
        "warning": {
            "fillColor": "#FF6B6B",
            "fontColor": "#FFFFFF",
            "borderColor": "#CC5555",
            "borderWidth": 2,
            "fontSize": 14,
            "fontWeight": "bold"
        },
        "info": {
            "fillColor": "#4ECDC4",
            "fontColor": "#FFFFFF",
            "borderColor": "#3DBDB5",
            "borderWidth": 2,
            "fontSize": 14,
            "fontWeight": "normal"
        },
        "success": {
            "fillColor": "#98D8C8",
            "fontColor": "#1B4332",
            "borderColor": "#7FC8B8",
            "borderWidth": 2,
            "fontSize": 14,
            "fontWeight": "normal"
        },
        "title": {
            "fillColor": "#2E86AB",
            "fontColor": "#FFFFFF",
            "borderColor": "#1A5C7A",
            "borderWidth": 3,
            "fontSize": 24,
            "fontWeight": "bold"
        },
        "subtitle": {
            "fillColor": "#A23B72",
            "fontColor": "#FFFFFF",
            "borderColor": "#7A2A55",
            "borderWidth": 2,
            "fontSize": 18,
            "fontWeight": "bold"
        },
        "emphasis": {
            "fillColor": "#F18F01",
            "fontColor": "#FFFFFF",
            "borderColor": "#C97701",
            "borderWidth": 2,
            "fontSize": 14,
            "fontWeight": "bold",
            "fontStyle": "italic"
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


def get_font_family(name: str) -> str:
    """
    获取字体家族
    
    Args:
        name: 字体名称或预设名
        
    Returns:
        字体家族字符串
    """
    if name in FONT_FAMILIES:
        return FONT_FAMILIES[name]
    return name


def get_font_size(name: str) -> int:
    """
    获取字体大小
    
    Args:
        name: 预设名 (xs/sm/md/lg/xl/xxl/title/heading) 或直接数字
        
    Returns:
        字体大小 (pt)
    """
    if isinstance(name, (int, float)):
        return max(8, min(72, int(name)))
    return FONT_SIZES.get(name, 12)


def get_font_weight(name: str) -> int:
    """
    获取字体粗细值
    
    Args:
        name: 预设名 (thin/light/normal/bold 等) 或直接数字
        
    Returns:
        字体粗细 (100-900)
    """
    if isinstance(name, int):
        return max(100, min(900, name))
    return FONT_WEIGHTS.get(name, 400)
