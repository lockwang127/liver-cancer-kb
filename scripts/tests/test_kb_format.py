#!/usr/bin/env python3
"""
测试知识库格式是否符合schema规范
"""

import json
import sys
from pathlib import Path

# 路径配置
BASE_DIR = Path(__file__).parent.parent.parent
KB_FILE = BASE_DIR / "data" / "kb.json"
SCHEMA_FILE = BASE_DIR / "schemas" / "triplet_schema.json"


def load_json(file_path):
    """加载JSON文件"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"错误: 文件不存在 - {file_path}")
        return None
    except json.JSONDecodeError as e:
        print(f"错误: JSON解析失败 - {e}")
        return None


def validate_triplet(triplet, index):
    """验证单个三元组"""
    required_fields = ["head", "relation", "tail", "source", "evidence", "domain", "confidence"]
    errors = []

    for field in required_fields:
        if field not in triplet:
            errors.append(f"  [三元组 #{index+1}] 缺少必填字段: {field}")

    if "confidence" in triplet:
        conf = triplet["confidence"]
        if not isinstance(conf, (int, float)) or conf < 0 or conf > 1:
            errors.append(f"  [三元组 #{index+1}] confidence必须是0-1之间的数字，当前值: {conf}")

    if "domain" in triplet:
        valid_domains = ["epidemiology", "biomarkers_staging", "csco_guideline", "treatment", "diagnosis", "prognosis", "other"]
        if triplet["domain"] not in valid_domains:
            errors.append(f"  [三元组 #{index+1}] domain值无效: {triplet['domain']}，可选值: {valid_domains}")

    if "pmid" in triplet and triplet["pmid"]:
        pmid = triplet["pmid"]
        if not pmid.isdigit() or len(pmid) < 6 or len(pmid) > 9:
            errors.append(f"  [三元组 #{index+1}] pmid格式不正确: {pmid}")

    return errors


def test_kb_format():
    """测试知识库格式"""
    print("=" * 50)
    print("知识库格式验证测试")
    print("=" * 50)

    # 检查文件是否存在
    if not KB_FILE.exists():
        print(f"错误: 知识库文件不存在 - {KB_FILE}")
        print("请先运行 scripts/build_kb.py 构建知识库")
        return False

    # 加载知识库
    kb = load_json(KB_FILE)
    if kb is None:
        return False

    print(f"\n[OK] 知识库文件加载成功")

    # 验证顶层结构
    required_top = ["name", "version", "total_triplets", "triplets"]
    for field in required_top:
        if field not in kb:
            print(f"错误: 知识库缺少必填字段: {field}")
            return False
    print(f"[OK] 顶层结构验证通过")

    # 验证三元组
    triplets = kb.get("triplets", [])
    if not triplets:
        print("错误: 知识库中没有三元组数据")
        return False

    print(f"[OK] 知识库包含 {len(triplets)} 条三元组")

    # 验证每个三元组
    all_errors = []
    domains = set()

    for i, triplet in enumerate(triplets):
        errors = validate_triplet(triplet, i)
        all_errors.extend(errors)

        if "domain" in triplet:
            domains.add(triplet["domain"])

    if all_errors:
        print(f"\n发现 {len(all_errors)} 个格式错误:")
        for error in all_errors[:20]:  # 最多显示20个错误
            print(error)
        if len(all_errors) > 20:
            print(f"  ... 还有 {len(all_errors) - 20} 个错误")
        return False

    print(f"[OK] 所有 {len(triplets)} 条三元组格式验证通过")

    # 打印域统计
    print(f"\n[OK] 知识域统计:")
    for domain in sorted(domains):
        count = sum(1 for t in triplets if t.get("domain") == domain)
        print(f"    - {domain}: {count} 条")

    print("\n" + "=" * 50)
    print("测试结果: 全部通过!")
    print("=" * 50)
    return True


if __name__ == "__main__":
    success = test_kb_format()
    sys.exit(0 if success else 1)
