#!/usr/bin/env python3
"""
颜色系统测试
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.color_utils import (
    normalize_color,
    hex_to_rgb,
    rgb_to_hex,
    lighten_color,
    darken_color,
    get_preset_style,
    get_palette,
    validate_style,
    NODE_COLORS,
    BASIC_COLORS
)


def test_normalize_color():
    """测试颜色标准化"""
    print("=" * 50)
    print("测试 1: 颜色标准化")
    print("=" * 50)
    
    tests = [
        ("#FF6B6B", "#FF6B6B"),
        ("#F66", "#FF6666"),
        ("red", "#FF0000"),
        ("blue", "#0000FF"),
        ("rgb(255, 107, 107)", "#FF6B6B"),
        ("rgba(0, 0, 0, 0.5)", "#000000"),
        ("", "#000000"),
    ]
    
    passed = 0
    for input_color, expected in tests:
        result = normalize_color(input_color)
        if result == expected:
            print(f"✓ {input_color!r} -> {result}")
            passed += 1
        else:
            print(f"✗ {input_color!r} -> {result} (期望：{expected})")
    
    print(f"\n通过：{passed}/{len(tests)}")
    return passed == len(tests)


def test_color_conversion():
    """测试颜色格式转换"""
    print("\n" + "=" * 50)
    print("测试 2: 颜色格式转换")
    print("=" * 50)
    
    # hex -> rgb
    rgb = hex_to_rgb("#FF6B6B")
    assert rgb == (255, 107, 107), f"hex_to_rgb 失败：{rgb}"
    print(f"✓ hex_to_rgb: #FF6B6B -> {rgb}")
    
    # rgb -> hex
    hex_color = rgb_to_hex(255, 107, 107)
    assert hex_color == "#FF6B6B", f"rgb_to_hex 失败：{hex_color}"
    print(f"✓ rgb_to_hex: (255,107,107) -> {hex_color}")
    
    # 调亮/调暗
    lighter = lighten_color("#FF6B6B", 0.2)
    print(f"✓ lighten: #FF6B6B -> {lighter}")
    
    darker = darken_color("#FF6B6B", 0.2)
    print(f"✓ darken: #FF6B6B -> {darker}")
    
    return True


def test_preset_styles():
    """测试预设样式"""
    print("\n" + "=" * 50)
    print("测试 3: 预设样式")
    print("=" * 50)
    
    presets = ["default", "highlight", "warning", "info", "success"]
    
    for name in presets:
        style = get_preset_style(name)
        assert "fillColor" in style, f"{name} 缺少 fillColor"
        assert "fontColor" in style, f"{name} 缺少 fontColor"
        print(f"✓ {name}: fillColor={style['fillColor']}, fontColor={style['fontColor']}")
    
    return True


def test_palettes():
    """测试色板"""
    print("\n" + "=" * 50)
    print("测试 4: 色板")
    print("=" * 50)
    
    palettes = ["business", "fresh", "dark", "basic"]
    
    for name in palettes:
        palette = get_palette(name)
        assert len(palette) > 0, f"{name} 色板为空"
        print(f"✓ {name}: {len(palette)} 种颜色")
    
    # 测试具体颜色
    business = get_palette("business")
    assert "primary" in business
    print(f"✓ business.primary = {business['primary']}")
    
    return True


def test_validate_style():
    """测试样式验证"""
    print("\n" + "=" * 50)
    print("测试 5: 样式验证")
    print("=" * 50)
    
    # 有效样式
    valid_styles = [
        {"fillColor": "#FF6B6B"},
        {"fillColor": "red"},
        {"fillColor": "rgb(255,0,0)"},
        {"fontSize": 14},
        {"borderWidth": 2},
        {},
        None,
    ]
    
    for style in valid_styles:
        is_valid, error = validate_style(style)
        if is_valid:
            print(f"✓ {style} 有效")
        else:
            print(f"✗ {style} 应该有效但报错：{error}")
            return False
    
    # 无效样式
    invalid_styles = [
        {"fontSize": 5},      # 太小
        {"fontSize": 100},    # 太大
        {"borderWidth": -1},  # 负数
        {"borderWidth": 50},  # 太大
    ]
    
    for style in invalid_styles:
        is_valid, error = validate_style(style)
        if not is_valid:
            print(f"✓ {style} 正确识别为无效：{error}")
        else:
            print(f"✗ {style} 应该无效但通过了")
            return False
    
    return True


def test_node_colors():
    """测试节点颜色列表"""
    print("\n" + "=" * 50)
    print("测试 6: 节点颜色列表")
    print("=" * 50)
    
    assert len(NODE_COLORS) > 0, "NODE_COLORS 为空"
    print(f"✓ 预定义 {len(NODE_COLORS)} 种节点颜色")
    
    for i, color in enumerate(NODE_COLORS[:5]):
        assert color.startswith("#"), f"颜色格式错误：{color}"
        print(f"  [{i}] {color}")
    
    return True


def main():
    print("颜色系统测试")
    print("时间:", __import__('datetime').datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print()
    
    results = []
    
    results.append(("颜色标准化", test_normalize_color()))
    results.append(("颜色转换", test_color_conversion()))
    results.append(("预设样式", test_preset_styles()))
    results.append(("色板", test_palettes()))
    results.append(("样式验证", test_validate_style()))
    results.append(("节点颜色", test_node_colors()))
    
    print("\n" + "=" * 50)
    print("测试汇总")
    print("=" * 50)
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{name}: {status}")
    
    print(f"\n总计：{passed}/{total} 通过\n")
    
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
