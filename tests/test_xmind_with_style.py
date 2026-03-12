#!/usr/bin/env python3
"""
XMind 带样式生成测试
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.xmind_generator import generate_xmind
from app.xmind_parser import parse_xmind
import json


def test_basic_colors():
    """测试基础颜色"""
    print("=" * 50)
    print("测试 1: 基础颜色样式")
    print("=" * 50)
    
    tree = {
        "title": "彩色思维导图",
        "style": {
            "fillColor": "#2E86AB",
            "fontColor": "#FFFFFF"
        },
        "children": [
            {
                "title": "红色节点",
                "style": {"fillColor": "#FF6B6B", "fontColor": "#FFFFFF"}
            },
            {
                "title": "绿色节点",
                "style": {"fillColor": "#98D8C8"}
            },
            {
                "title": "蓝色节点",
                "style": {"fillColor": "#45B7D1", "fontColor": "#FFFFFF"}
            }
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_colors.xmind")
        print(f"✓ 生成成功：{filepath}")
        
        # 验证解析
        parsed = parse_xmind(filepath)
        print(f"✓ 解析成功：{parsed['title']}")
        print(f"✓ 子节点数：{len(parsed['children'])}")
        
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def test_preset_styles():
    """测试预设样式"""
    print("\n" + "=" * 50)
    print("测试 2: 预设样式")
    print("=" * 50)
    
    tree = {
        "title": "预设样式测试",
        "style": "highlight",
        "children": [
            {"title": "警告", "style": "warning"},
            {"title": "信息", "style": "info"},
            {"title": "成功", "style": "success"}
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_presets.xmind")
        print(f"✓ 生成成功：{filepath}")
        
        parsed = parse_xmind(filepath)
        print(f"✓ 根样式：{parsed.get('style', '无')}")
        
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def test_palette_colors():
    """测试色板颜色"""
    print("\n" + "=" * 50)
    print("测试 3: 色板颜色")
    print("=" * 50)
    
    tree = {
        "title": "商务主题",
        "style": {
            "fillColor": "palette:business.primary",
            "fontColor": "#FFFFFF"
        },
        "children": [
            {
                "title": "次要色",
                "style": {"fillColor": "palette:business.secondary"}
            },
            {
                "title": "强调色",
                "style": {"fillColor": "palette:business.accent"}
            }
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_palette.xmind")
        print(f"✓ 生成成功：{filepath}")
        
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def test_auto_coloring():
    """测试自动配色"""
    print("\n" + "=" * 50)
    print("测试 4: 自动配色")
    print("=" * 50)
    
    from app.color_utils import NODE_COLORS
    
    tree = {
        "title": "自动配色示例",
        "children": []
    }
    
    # 自动生成 8 个不同颜色的子节点
    for i in range(8):
        tree["children"].append({
            "title": f"节点 {i+1}",
            "style": {"fillColor": NODE_COLORS[i % len(NODE_COLORS)]}
        })
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_auto_color.xmind")
        print(f"✓ 生成成功：{filepath}")
        print(f"✓ 子节点数：{len(tree['children'])}")
        
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def main():
    print("XMind 样式功能测试")
    print("时间:", __import__('datetime').datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print()
    
    results = []
    
    results.append(("基础颜色", test_basic_colors()))
    results.append(("预设样式", test_preset_styles()))
    results.append(("色板颜色", test_palette_colors()))
    results.append(("自动配色", test_auto_coloring()))
    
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
