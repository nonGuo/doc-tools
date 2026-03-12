#!/usr/bin/env python3
"""
XMind 字体样式生成测试
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.xmind_generator import generate_xmind
from app.xmind_parser import parse_xmind


def test_font_sizes():
    """测试不同字体大小"""
    print("=" * 50)
    print("测试 1: 字体大小")
    print("=" * 50)
    
    tree = {
        "title": "字体大小示例",
        "style": {"fontSize": "title", "fillColor": "#2E86AB"},
        "children": [
            {"title": "超大字体", "style": {"fontSize": "xxl"}},
            {"title": "大字体", "style": {"fontSize": "lg"}},
            {"title": "中等字体", "style": {"fontSize": "md"}},
            {"title": "小字体", "style": {"fontSize": "sm"}},
            {"title": "自定义 20pt", "style": {"fontSize": 20}},
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_font_sizes.xmind")
        print(f"✓ 生成成功：{filepath}")
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def test_font_weights():
    """测试不同字体粗细"""
    print("\n" + "=" * 50)
    print("测试 2: 字体粗细")
    print("=" * 50)
    
    tree = {
        "title": "字体粗细示例",
        "children": [
            {"title": "极细 (thin)", "style": {"fontWeight": "thin"}},
            {"title": "细 (light)", "style": {"fontWeight": "light"}},
            {"title": "正常 (normal)", "style": {"fontWeight": "normal"}},
            {"title": "中等 (medium)", "style": {"fontWeight": "medium"}},
            {"title": "粗体 (bold)", "style": {"fontWeight": "bold"}},
            {"title": "极粗 (black)", "style": {"fontWeight": "black"}},
            {"title": "数字 700", "style": {"fontWeight": 700}},
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_font_weights.xmind")
        print(f"✓ 生成成功：{filepath}")
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def test_font_styles():
    """测试字体风格"""
    print("\n" + "=" * 50)
    print("测试 3: 字体风格")
    print("=" * 50)
    
    tree = {
        "title": "字体风格示例",
        "children": [
            {"title": "正常 (normal)", "style": {"fontStyle": "normal"}},
            {"title": "斜体 (italic)", "style": {"fontStyle": "italic"}},
            {"title": "倾斜 (oblique)", "style": {"fontStyle": "oblique"}},
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_font_styles.xmind")
        print(f"✓ 生成成功：{filepath}")
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def test_font_families():
    """测试字体家族"""
    print("\n" + "=" * 50)
    print("测试 4: 字体家族")
    print("=" * 50)
    
    tree = {
        "title": "字体家族示例",
        "children": [
            {"title": "默认 (default)", "style": {"fontFamily": "default"}},
            {"title": "衬线 (serif)", "style": {"fontFamily": "serif"}},
            {"title": "无衬线 (sans)", "style": {"fontFamily": "sans"}},
            {"title": "等宽 (mono)", "style": {"fontFamily": "mono"}},
            {"title": "中文 (chinese)", "style": {"fontFamily": "chinese"}},
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_font_families.xmind")
        print(f"✓ 生成成功：{filepath}")
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def test_combined_styles():
    """测试组合样式"""
    print("\n" + "=" * 50)
    print("测试 5: 组合样式")
    print("=" * 50)
    
    tree = {
        "title": "组合样式示例",
        "style": {
            "fillColor": "#2E86AB",
            "fontColor": "#FFFFFF",
            "fontSize": "title",
            "fontWeight": "bold"
        },
        "children": [
            {
                "title": "重点内容",
                "style": {
                    "fillColor": "#FF6B6B",
                    "fontColor": "#FFFFFF",
                    "fontSize": "lg",
                    "fontWeight": "bold",
                    "fontStyle": "italic"
                }
            },
            {
                "title": "提示信息",
                "style": {
                    "fillColor": "#4ECDC4",
                    "fontColor": "#FFFFFF",
                    "fontSize": "md"
                }
            },
            {
                "title": "成功状态",
                "style": {
                    "fillColor": "#98D8C8",
                    "fontSize": "md",
                    "fontWeight": "medium"
                }
            }
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_combined_styles.xmind")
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
    """测试预设样式（含字体）"""
    print("\n" + "=" * 50)
    print("测试 6: 预设样式")
    print("=" * 50)
    
    tree = {
        "title": "预设样式测试",
        "style": "title",
        "children": [
            {"title": "高亮", "style": "highlight"},
            {"title": "警告", "style": "warning"},
            {"title": "信息", "style": "info"},
            {"title": "成功", "style": "success"},
            {"title": "强调", "style": "emphasis"},
        ]
    }
    
    try:
        filepath = generate_xmind(tree, "/tmp/test_preset_fonts.xmind")
        print(f"✓ 生成成功：{filepath}")
        return True
    except Exception as e:
        print(f"✗ 失败：{e}")
        return False


def main():
    print("XMind 字体样式测试")
    print("时间:", __import__('datetime').datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print()
    
    results = []
    
    results.append(("字体大小", test_font_sizes()))
    results.append(("字体粗细", test_font_weights()))
    results.append(("字体风格", test_font_styles()))
    results.append(("字体家族", test_font_families()))
    results.append(("组合样式", test_combined_styles()))
    results.append(("预设样式", test_preset_styles()))
    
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
