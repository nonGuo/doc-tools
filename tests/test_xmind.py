#!/usr/bin/env python3
"""
XMind 功能测试脚本
测试生成和解析功能
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.xmind_generator import generate_xmind, XMindGenerator
from app.xmind_parser import parse_xmind, parse_xmind_to_json
import json


def test_generate():
    """测试 XMind 生成功能"""
    print("=" * 50)
    print("测试 1: 生成 XMind 文件")
    print("=" * 50)
    
    # 创建测试数据
    tree = {
        "title": "项目规划",
        "note": "2024 年度项目总体规划",
        "children": [
            {
                "title": "需求分析",
                "note": "收集并分析用户需求",
                "children": [
                    {"title": "用户调研"},
                    {"title": "竞品分析"}
                ]
            },
            {
                "title": "开发阶段",
                "children": [
                    {
                        "title": "前端开发",
                        "children": [
                            {"title": "UI 设计"},
                            {"title": "页面开发"}
                        ]
                    },
                    {
                        "title": "后端开发",
                        "children": [
                            {"title": "API 设计"},
                            {"title": "数据库设计"}
                        ]
                    }
                ]
            },
            {"title": "测试上线"}
        ]
    }
    
    # 生成文件
    output_path = "/tmp/test_mindmap.xmind"
    try:
        filepath = generate_xmind(tree, output_path=output_path)
        print(f"✓ 生成成功：{filepath}")
        print(f"✓ 文件大小：{os.path.getsize(filepath)} bytes")
        return True
    except Exception as e:
        print(f"✗ 生成失败：{e}")
        return False


def test_parse():
    """测试 XMind 解析功能"""
    print("\n" + "=" * 50)
    print("测试 2: 解析 XMind 文件")
    print("=" * 50)
    
    input_path = "/tmp/test_mindmap.xmind"
    
    if not os.path.exists(input_path):
        print("✗ 测试文件不存在，请先生成")
        return False
    
    try:
        # 解析为字典
        tree = parse_xmind(input_path)
        print(f"✓ 解析成功")
        print(f"✓ 根标题：{tree.get('title')}")
        print(f"✓ 子节点数：{len(tree.get('children', []))}")
        
        # 打印 JSON 结构
        print("\n解析结果 JSON:")
        print(json.dumps(tree, ensure_ascii=False, indent=2))
        return True
    except Exception as e:
        print(f"✗ 解析失败：{e}")
        return False


def test_roundtrip():
    """测试 解析→生成 往返"""
    print("\n" + "=" * 50)
    print("测试 3: 往返测试 (解析→生成)")
    print("=" * 50)
    
    input_path = "/tmp/test_mindmap.xmind"
    output_path = "/tmp/test_mindmap_roundtrip.xmind"
    
    if not os.path.exists(input_path):
        print("✗ 测试文件不存在")
        return False
    
    try:
        # 1. 解析
        tree = parse_xmind(input_path)
        print(f"✓ 解析完成")
        
        # 2. 修改内容
        original_title = tree.get("title")
        tree["title"] = f"{original_title} (已修改)"
        tree["children"].append({"title": "新增节点"})
        print(f"✓ 内容修改完成")
        
        # 3. 重新生成
        filepath = generate_xmind(tree, output_path=output_path)
        print(f"✓ 重新生成成功：{filepath}")
        
        # 4. 验证
        tree2 = parse_xmind(filepath)
        print(f"✓ 验证：新标题 = {tree2.get('title')}")
        print(f"✓ 验证：子节点数 = {len(tree2.get('children', []))}")
        
        return True
    except Exception as e:
        print(f"✗ 往返测试失败：{e}")
        return False


def main():
    print("XMind 功能测试")
    print("开始时间:", __import__('datetime').datetime.now())
    print()
    
    results = []
    
    # 测试生成
    results.append(("生成", test_generate()))
    
    # 测试解析
    results.append(("解析", test_parse()))
    
    # 测试往返
    results.append(("往返", test_roundtrip()))
    
    # 汇总
    print("\n" + "=" * 50)
    print("测试汇总")
    print("=" * 50)
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{name}: {status}")
    
    print(f"\n总计：{passed}/{total} 通过")
    
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
