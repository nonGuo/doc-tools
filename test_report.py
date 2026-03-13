#!/usr/bin/env python3
"""
生成测试报告
"""

import subprocess
import sys

# 运行测试
result = subprocess.run(
    ['python3', 'comprehensive_test.py'],
    capture_output=True,
    text=True,
    cwd='/home/admin/.openclaw/workspace/doc-tools'
)

# 输出结果
print(result.stdout)
if result.stderr:
    print("\n⚠️  错误输出:")
    print(result.stderr)

print(f"\n退出码：{result.returncode}")

# 提取关键信息
output = result.stdout

if "🎉 所有测试通过" in output:
    print("\n" + "="*70)
    print("✅ 测试状态：全部通过")
    print("="*70)
    
    # 提取各阶段结果
    stages = [
        "第一阶段：基础功能测试",
        "第二阶段：高级功能测试",
        "第三阶段：目录生成测试",
        "第三阶段：模板系统测试",
        "第三阶段：批量处理测试",
        "文件保存测试",
        "边界情况测试"
    ]
    
    for stage in stages:
        if stage in output:
            print(f"✅ {stage}")
    
else:
    print("\n⚠️  部分测试未通过，请查看上面的详细信息")

sys.exit(result.returncode)
