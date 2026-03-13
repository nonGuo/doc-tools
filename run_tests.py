#!/usr/bin/env python3
"""运行测试并生成报告"""

import subprocess
import sys
from datetime import datetime

print("="*70)
print("🧪 DOC-Tools 综合测试")
print("="*70)
print(f"测试时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()

# 运行综合测试
result = subprocess.run(
    ['python3', 'comprehensive_test.py'],
    capture_output=True,
    text=True,
    cwd='/home/admin/.openclaw/workspace/doc-tools'
)

# 输出结果
print(result.stdout)

# 提取关键信息
output = result.stdout
lines = output.split('\n')

# 查找测试结果
for line in lines:
    if '✅ 通过' in line or '❌ 失败' in line or '📋 总计' in line or '📈 成功率' in line:
        print(line)

print("\n" + "="*70)
if result.returncode == 0:
    print("✅ 测试状态：全部通过")
else:
    print("⚠️  测试状态：部分失败")
print("="*70)

sys.exit(result.returncode)
