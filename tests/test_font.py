#!/usr/bin/env python3
"""
字体控制功能测试
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.color_utils import (
    get_font_family,
    get_font_size,
    get_font_weight,
    FONT_FAMILIES,
    FONT_SIZES,
    FONT_WEIGHTS,
    validate_style
)


def test_font_families():
    """测试字体家族"""
    print("=" * 50)
    print("测试 1: 字体家族")
    print("=" * 50)
    
    # 测试预设
    for name in ["default", "serif", "sans", "mono", "chinese"]:
        family = get_font_family(name)
        print(f"✓ {name}: {family[:50]}...")
    
    # 测试自定义
    custom = get_font_family("Custom Font")
    assert custom == "Custom Font"
    print(f"✓ 自定义字体：{custom}")
    
    return True


def test_font_sizes():
    """测试字体大小"""
    print("\n" + "=" * 50)
    print("测试 2: 字体大小")
    print("=" * 50)
    
    # 测试预设
    for name in ["xs", "sm", "md", "lg", "xl", "xxl", "title", "heading"]:
        size = get_font_size(name)
        print(f"✓ {name}: {size}pt")
    
    # 测试数字输入
    assert get_font_size(16) == 16
    assert get_font_size(100) == 72  # 最大值限制
    assert get_font_size(5) == 8     # 最小值限制
    print(f"✓ 数字输入：16 -> {get_font_size(16)}pt")
    print(f"✓ 边界值：100 -> {get_font_size(100)}pt (限制为 72)")
    print(f"✓ 边界值：5 -> {get_font_size(5)}pt (限制为 8)")
    
    return True


def test_font_weights():
    """测试字体粗细"""
    print("\n" + "=" * 50)
    print("测试 3: 字体粗细")
    print("=" * 50)
    
    # 测试预设
    for name in ["thin", "light", "normal", "medium", "bold", "black"]:
        weight = get_font_weight(name)
        print(f"✓ {name}: {weight}")
    
    # 测试数字输入
    assert get_font_weight(400) == 400
    assert get_font_weight(900) == 900
    assert get_font_weight(50) == 100   # 最小值限制
    assert get_font_weight(950) == 900  # 最大值限制
    print(f"✓ 数字输入：400 -> {get_font_weight(400)}")
    print(f"✓ 边界值：50 -> {get_font_weight(50)} (限制为 100)")
    
    return True


def test_style_validation():
    """测试字体样式验证"""
    print("\n" + "=" * 50)
    print("测试 4: 字体样式验证")
    print("=" * 50)
    
    # 有效的字体样式
    valid_styles = [
        {"fontSize": 14},
        {"fontSize": "lg"},
        {"fontWeight": "bold"},
        {"fontWeight": 700},
        {"fontFamily": "Arial"},
        {"fontFamily": "chinese"},
        {"fontStyle": "italic"},
        {"textAlign": "center"},
        {"fontSize": 16, "fontWeight": "bold", "fontStyle": "italic"},
    ]
    
    print("有效样式:")
    for style in valid_styles:
        is_valid, error = validate_style(style)
        if is_valid:
            print(f"  ✓ {style}")
        else:
            print(f"  ✗ {style} 应该有效：{error}")
            return False
    
    # 无效的字体样式
    invalid_styles = [
        {"fontSize": 5},       # 太小
        {"fontSize": 100},     # 太大
        {"fontWeight": "ultra"},  # 无效的预设
        {"fontWeight": 950},   # 超出范围
        {"fontStyle": "underline"},  # 无效的风格
        {"textAlign": "middle"},     # 无效的对齐
    ]
    
    print("\n无效样式:")
    for style in invalid_styles:
        is_valid, error = validate_style(style)
        if not is_valid:
            print(f"  ✓ {style} 正确识别为无效：{error}")
        else:
            print(f"  ✗ {style} 应该无效但通过了")
            return False
    
    return True


def test_preset_styles_with_fonts():
    """测试带字体的预设样式"""
    print("\n" + "=" * 50)
    print("测试 5: 预设样式 (含字体)")
    print("=" * 50)
    
    from app.color_utils import get_preset_style
    
    presets = ["default", "highlight", "warning", "title", "subtitle", "emphasis"]
    
    for name in presets:
        style = get_preset_style(name)
        print(f"\n{name}:")
        if "fontSize" in style:
            print(f"  fontSize: {style['fontSize']}pt")
        if "fontWeight" in style:
            print(f"  fontWeight: {style['fontWeight']}")
        if "fontStyle" in style:
            print(f"  fontStyle: {style['fontStyle']}")
    
    return True


def main():
    print("字体控制功能测试")
    print("时间:", __import__('datetime').datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print()
    
    results = []
    
    results.append(("字体家族", test_font_families()))
    results.append(("字体大小", test_font_sizes()))
    results.append(("字体粗细", test_font_weights()))
    results.append(("样式验证", test_style_validation()))
    results.append(("预设样式", test_preset_styles_with_fonts()))
    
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
