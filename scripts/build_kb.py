#!/usr/bin/env python3
"""
肝癌知识库构建脚本
将多个知识图谱JSON文件合并为一个kb.json
"""

import json
import os
from pathlib import Path
from datetime import datetime

# 路径配置
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data" / "knowledge-graph"
KB_OUTPUT = BASE_DIR / "data" / "kb.json"
KB_META_OUTPUT = BASE_DIR / "data" / "kb_meta.json"

# 知识域映射
DOMAIN_NAMES = {
    "epidemiology": "流行病学",
    "biomarkers_staging": "分期系统与生物标志物",
    "csco_guideline": "CSCO指南推荐",
    "treatment": "治疗方案"
}


def load_knowledge_graphs():
    """加载所有知识图谱文件"""
    kg_files = list(DATA_DIR.glob("*.json"))
    print(f"发现 {len(kg_files)} 个知识图谱文件")

    all_triplets = []
    domain_stats = {}

    for kg_file in kg_files:
        with open(kg_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        domain = data.get("domain", "unknown")
        triplets = data.get("triplets", [])

        all_triplets.extend(triplets)

        if domain not in domain_stats:
            domain_stats[domain] = {
                "count": 0,
                "file": kg_file.name
            }
        domain_stats[domain]["count"] += len(triplets)

        print(f"  - {kg_file.name}: {len(triplets)} 条三元组 (域: {domain})")

    return all_triplets, domain_stats


def build_knowledge_base():
    """构建知识库"""
    print("=" * 50)
    print("肝癌知识库构建开始")
    print("=" * 50)

    # 加载知识图谱
    triplets, domain_stats = load_knowledge_graphs()

    # 构建知识库
    kb = {
        "name": "肝癌知识库",
        "name_en": "Liver Cancer Knowledge Base",
        "version": "1.0.0",
        "build_at": datetime.now().isoformat(),
        "description": "基于CSCO 2024指南等权威来源构建的肝癌结构化知识库",
        "total_triplets": len(triplets),
        "domains": list(domain_stats.keys()),
        "triplets": triplets
    }

    # 保存kb.json
    with open(KB_OUTPUT, "w", encoding="utf-8") as f:
        json.dump(kb, f, ensure_ascii=False, indent=2)

    print(f"\n知识库已保存至: {KB_OUTPUT}")

    # 构建元数据
    domain_info = {}
    for domain, stats in domain_stats.items():
        domain_info[domain] = {
            "name": DOMAIN_NAMES.get(domain, domain),
            "count": stats["count"],
            "source_file": stats["file"]
        }

    meta = {
        "version": "1.0.0",
        "build_at": datetime.now().isoformat(),
        "total_triplets": len(triplets),
        "total_domains": len(domain_stats),
        "domains": domain_info,
        "schema": "https://raw.githubusercontent.com/lockwang127/liver-cancer-kb/main/schemas/triplet_schema.json"
    }

    # 保存kb_meta.json
    with open(KB_META_OUTPUT, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"元数据已保存至: {KB_META_OUTPUT}")

    # 打印统计信息
    print("\n" + "=" * 50)
    print("知识库统计")
    print("=" * 50)
    print(f"总三元组数: {len(triplets)}")
    print(f"知识域数: {len(domain_stats)}")
    print("\n各域详情:")
    for domain, stats in domain_stats.items():
        domain_display = DOMAIN_NAMES.get(domain, domain)
        print(f"  - {domain_display} ({domain}): {stats['count']} 条")

    return kb, meta


if __name__ == "__main__":
    kb, meta = build_knowledge_base()
    print("\n构建完成!")
