# 肝癌知识库 (Liver Cancer Knowledge Base)

基于CSCO 2024指南等权威来源构建的结构化肝癌医学知识库。

## 概述

本知识库收录肝癌（肝细胞癌HCC）相关的结构化医学知识，采用知识三元组（Head-Relation-Tail）格式存储，支持RAG应用和大语言模型集成。

## 知识域

| 领域 | 说明 | 三元组数 |
|------|------|----------|
| 流行病学 | 发病率、死亡率、病因分析 | ~16条 |
| 分期与标志物 | BCLC/CNLC分期、Child-Pugh分级、AFP | ~18条 |
| CSCO指南推荐 | 各分期治疗推荐、药物方案 | ~18条 |
| 治疗方案 | 手术、消融、移植、TACE、靶向免疫 | ~18条 |

## 仓库结构

```
liver-cancer-kb/
├── data/
│   ├── knowledge-graph/    # 源知识图谱文件
│   │   ├── epidemiology.json
│   │   ├── biomarkers.json
│   │   ├── csco_2024.json
│   │   └── treatment.json
│   ├── kb.json              # 构建后的知识库
│   └── kb_meta.json         # 知识库元数据
├── scripts/
│   ├── build_kb.py          # 构建知识库
│   ├── sync_to_github.py     # 同步到GitHub
│   └── tests/
│       └── test_kb_format.py # 格式验证测试
├── schemas/
│   └── triplet_schema.json   # 三元组数据模型
└── docs/
    └── domain_guide.md       # 领域指南
```

## 快速开始

### 构建知识库

```bash
python3 scripts/build_kb.py
```

### 验证格式

```bash
python3 scripts/tests/test_kb_format.py
```

### 同步到GitHub

```bash
python3 scripts/sync_to_github.py
```

## 知识三元组格式

```json
{
  "head": "肝细胞癌(HCC)",
  "relation": "全球年新发病例数",
  "tail": "约90万例",
  "source": "WHO GLOBOCAN 2022",
  "evidence": "GLOBOCAN 2022全球癌症统计数据",
  "domain": "epidemiology",
  "confidence": 0.95,
  "pmid": "35877246"
}
```

## 核心知识摘要

### 流行病学
- 中国2022年新发病例：36.77万例
- 中国2022年死亡人数：31.65万例
- 病死比：约86%
- 主要病因：HBV感染(>50%)、肝硬化(80-90%合并)

### 分期系统
- **BCLC 0/A期**：极早期/早期，单个或3个肿瘤<3cm
- **CNLC Ia期**：单个肿瘤≤5cm，无血管侵犯
- **Child-Pugh A级**：5-6分，肝功能良好

### CSCO 2024一线推荐
- 早期：手术切除、消融、肝移植
- 中期：TACE
- 晚期：T+A方案（阿替利珠单抗+贝伐珠单抗）
- 靶向药：仑伐替尼、多纳非尼

## 数据来源

- CSCO 2024原发性肝癌诊疗指南
- WHO GLOBOCAN 2022
- AASLD 2023 Guidelines
- EASL 2022 Guidelines
- NCCN 2024 Guidelines
- IMbrave150、REFLECT、ZGDH3等临床研究

## License

本知识库内容仅供学术研究参考，具体诊疗方案请遵循临床指南并在专业医师指导下进行。

## 联系方式

如有问题或建议，请提交Issue。
