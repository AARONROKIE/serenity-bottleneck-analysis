# Serenity 瓶颈点投资法 — WorkBuddy 技能

> Serenity(@aleabitoreddit) 瓶颈点投资法的可操作版本。六步法：趋势确认 → 供应链逆向地图 → 瓶颈评分 → 标的筛选 → 估值仓位 → 催化剂跟踪。

## 简介

将 AI 变成一个供应链瓶颈猎人。给定一个投资主题/热点，走完整的公开来源研究流程，最终返回一份清晰的回答：

> 市场故事 → 系统变化 → 所需部件 → 供应链分层 → 稀缺约束 → 上市公司 → 证据 → 市场可能忽略的地方 → 什么情况说明这个判断错了

适合 AI 硬件、新能源、机器人、航天等有清晰产业链和技术壁垒的行业。

## 安装

将本仓库内容放入 WorkBuddy 的 skills 目录：

```bash
# 克隆到 skills 目录
git clone https://github.com/AARONROKIE/serenity-bottleneck-analysis.git \
  ~/.workbuddy/skills/serenity-bottleneck-analysis
```

## 前置依赖

| 依赖项 | 用途 | 是否需要 API Key |
|--------|------|-----------------|
| **iwencai-financial-search** | 财经新闻/公告/资金流向 | ✅ 需在[同花顺开放平台](https://openapi.iwencai.com)申请 |
| **neodata-financial-search** | 自然语言金融数据查询 | ❌ 无需额外配置 |
| **westock-data** | 结构化行情数据 | ❌ 无需额外配置 |
| **serenity_scorecard.py** | 本地瓶颈评分工具 | ❌ 纯本地运行 |

> ⚠️ 本仓库不包含任何 API Key，所有需要 Key 的依赖请自行前往对应平台申请配置。

## 使用方法

在 WorkBuddy 中触发：「用 Serenity 的方法分析 XX 行业」或「瓶颈分析 XX」。

### 本地评分工具

```bash
# 生成评分模板
python3 scripts/serenity_scorecard.py --template > my-thesis.json

# 评分并输出
python3 scripts/serenity_scorecard.py my-thesis.json
```

## 文件结构

```
serenity-bottleneck-analysis/
├── SKILL.md                          # 技能主文件
├── scripts/
│   └── serenity_scorecard.py         # 本地瓶颈评分工具
├── references/
│   ├── methodology.md                # 方法论详解
│   └── market-source-playbook.md     # 各市场数据源路径指南
├── assets/
│   ├── research-prompt-pack.md       # 研究提示词包
│   └── thesis-template.md           # 投资论文模板
└── .gitignore
```

## 免责声明

> 本工具的行业分析和选股建议仅供研究参考，不构成任何投资建议。瓶颈理论的核心是找到不可替代的物理开关，但技术路线可能突变、估值可能已提前透支。投资有风险，入市需谨慎。
