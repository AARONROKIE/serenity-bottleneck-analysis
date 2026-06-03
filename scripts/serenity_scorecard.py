#!/usr/bin/env python3
"""
Serenity 瓶颈评分卡 - 本地可重复评分工具
用法：
  python serenity_scorecard.py --template > my-thesis.json   # 生成模板
  python serenity_scorecard.py --format md my-thesis.json    # 评分
"""

import json
import sys

DIMENSIONS = {
    "A_供给集中度": {
        "question": "这个环节有多少家可替代供应商？",
        "scale": {
            0: "10家以上供应商，充分竞争",
            1: "5-10家供应商",
            2: "3-5家供应商",
            3: "2-3家双寡头格局",
            4: "接近垄断（1家主供+1家备选）",
            5: "绝对独家（全球仅1家可供应）"
        }
    },
    "B_技术壁垒": {
        "question": "进入这个环节的技术门槛多高？",
        "scale": {
            0: "无技术壁垒，工艺成熟",
            1: "轻度know-how，可快速复制",
            2: "存在一定专利保护",
            3: "显著专利+know-how壁垒",
            4: "极高壁垒（需十年+经验）",
            5: "物理定律级壁垒（材料/工艺极限）"
        }
    },
    "C_切换成本": {
        "question": "客户更换供应商需要多长时间？",
        "scale": {
            0: "零切换，即插即用",
            1: "数月至半年认证期",
            2: "约1年认证周期",
            3: "2-3年严格认证+测试",
            4: "3-5年系统级认证绑定",
            5: "系统级绑定，替换需重设计"
        }
    },
    "D_扩产难度": {
        "question": "现有供应商扩产需要多久？",
        "scale": {
            0: "可立即扩产（产能弹性大）",
            1: "数月即可完成扩产",
            2: "约1年扩产周期",
            3: "2年扩产周期",
            4: "3年+扩产周期",
            5: "几乎不可扩产（资源/场地受限）"
        }
    },
    "E_需求刚性": {
        "question": "下游对这个环节的依赖程度？",
        "scale": {
            0: "完全可选，可替代",
            1: "轻度需要，有替代方案",
            2: "中度依赖",
            3: "高度依赖，难以绕过",
            4: "缺了它影响整个系统",
            5: "没它全产业链停摆"
        }
    },
    "F_巨头绑定度": {
        "question": "大型客户对这个供应商的依赖程度？",
        "scale": {
            0: "与巨头无关",
            1: "间接关联",
            2: "依赖单一巨头",
            3: "多个巨头依赖",
            4: "在巨头的核心路线图中",
            5: "被巨头战略级绑定"
        }
    }
}

TEMPLATE = {
    "company": "",
    "ticker": "",
    "market_cap": "",
    "target_node": "",
    "layer": "",
    "scores": {k: 0 for k in DIMENSIONS},
    "notes": {k: "" for k in DIMENSIONS},
    "total": 0,
    "grade": ""
}

def calculate_grade(total):
    if total >= 25: return "S"
    if total >= 20: return "A"
    if total >= 15: return "B"
    if total >= 10: return "C"
    return "D"

def print_template():
    print(json.dumps(TEMPLATE, ensure_ascii=False, indent=2))

def score(input_file, output_format="md"):
    with open(input_file, "r") as f:
        data = json.load(f)
    
    total = sum(data["scores"].values())
    grade = calculate_grade(total)
    data["total"] = total
    data["grade"] = grade
    
    if output_format == "md":
        print(f"# 瓶颈评分卡\n")
        print(f"**标的**：{data['company']} ({data['ticker']})")
        print(f"**供应链节点**：{data['target_node']}  (Layer {data['layer']})")
        print(f"**市值**：{data['market_cap']}\n")
        
        print("## 评分明细\n")
        for k, v in DIMENSIONS.items():
            score = data["scores"][k]
            desc = v["scale"].get(score, "无效分数")
            note = data["notes"].get(k, "")
            print(f"### {k}：{score}/5")
            print(f"- {v['question']}")
            print(f"- 评分描述：{desc}")
            if note:
                print(f"- 备注：{note}")
            print()
        
        print(f"## 汇总")
        print(f"**总分**：{total}/30")
        print(f"**等级**：**{grade}级**")
        if grade == "S":
            print("**结论**：终极瓶颈 → 核心重仓候选")
        elif grade == "A":
            print("**结论**：强瓶颈 → 重点配置")
        elif grade == "B":
            print("**结论**：中等瓶颈 → 小仓配或观察")
        elif grade == "C":
            print("**结论**：弱瓶颈 → 跟踪不参与")
        else:
            print("**结论**：非瓶颈 → 直接忽略")
        
        # Save back
        with open(input_file, "w") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    return data

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] == "--help":
        print("用法：")
        print("  python serenity_scorecard.py --template           # 生成模板JSON")
        print("  python serenity_scorecard.py <input.json>         # 评分（默认markdown输出）")
        print("  python serenity_scorecard.py --format md <file>   # 评分并输出markdown")
        print("  python serenity_scorecard.py --format json <file> # 评分并输出JSON")
        sys.exit(0)
    
    if sys.argv[1] == "--template":
        print_template()
    elif sys.argv[1] == "--format":
        fmt = sys.argv[2]
        file_path = sys.argv[3]
        score(file_path, fmt)
    else:
        file_path = sys.argv[1]
        score(file_path, "md")
