# My AI Brain

这是我的个人 AI 助理记忆库：用来沉淀可复用的研究结论、设计决策、工作流程、复盘与验证记录，让 AI 助理能够在后续协作中理解上下文、延续经验。

它不是产品源码仓库；与具体代码实现相关的内容应保留在对应项目中，这里只存放经过整理、适合长期查阅的知识与工作产物。

## 从这里开始

| 现在要做什么 | 先看什么 |
|---|---|
| 选模板、找存放位置、接续一份旧文档 | [产物管理与中英文模板索引](docs/runbooks/artifact-management-structure-zh.md) |
| 测试中断后接手 | [测试报告 §2 当前任务检查点](docs/templates/test-report-template-zh.md) · [执行计划 §5 续跑规则](docs/templates/test-execution-plan-template-zh.md) |
| 从需求推进到实现、验证和交付 | [AI 辅助工程工作流](docs/runbooks/ai-augmented-engineering-workflow-zh.md) |
| 写代码、定接口、检查兼容性和失败路径 | [核心工程设计原则 R01–R10](docs/runbooks/core-engineering-design-rules-zh.md) |
| 给同事解释设计、走读代码或提出评审意见 | [工程写作规范](docs/runbooks/engineering-writing-guidelines-zh.md) |

例如，修一个边界明确的缺陷时，可以直接记录复现方式、改动和回归结果。只有在需要别人接手执行或验证条件较多时，才另写测试计划。已有的[道路画像设计](docs/designs/2026-08-16-ontario-g-test-newmarket-road-profile-design-zh.md)和[教学走廊测试报告](docs/test-reports/2026-08-16-ontario-g-test-road-profile-phase-3-corridor-zh.md)展示了设计与实测结果如何分开存放；历史文档保留原格式。

## 目录结构

```text
docs/
  templates/       可复用的文档模板
  research/        调研、比较与可行性分析
  selections/      技术选型决策
  roadmaps/        跨阶段路线图
  designs/         方案设计与关键决策
  test-plans/      待执行的测试方案与判据
  test-reports/    实际测试结果与验证记录
  reviews/         代码、补丁与设计评审
  rca/             故障或错误的根因分析
  postmortems/     对照设计与交付的复盘
  code-walkthroughs/ 代码或功能走读
  user-guides/     面向使用者的操作说明
  runbooks/        可重复执行的流程与通用工程实践
logs/              本地原始执行证据（通常不提交）
patches/           有价值的补丁快照
scripts/           仓库维护与辅助脚本
```

## 使用约定

- 新文档优先从 `docs/templates/` 中相应的模板创建。
- 按 `YYYY-MM-DD-topic-zh.md` 或 `YYYY-MM-DD-topic-en.md` 格式命名日期文档。
- 将可长期复用的结论整理到 `docs/`；原始日志仅作为佐证。
- AI 生成的内容视为草稿，提交前应由人确认事实、链接和结论。
- 不提交密钥、令牌、私有地址、大型原始日志、归档文件或二进制文件。

仓库协作规则见 [CLAUDE.md](CLAUDE.md)（`AGENTS.md` 指向同一份规则）。

## 本地检查

暂存检查覆盖仓库内所有路径，包括中文和含换行的文件名。常见归档、轮转或压缩日志、`perf.data`、`driver-events.jsonl`、数字分片（如 `.part-001`）、PID 文件和临时文件会被拦截。原始证据留在本地；提交脱敏摘要或必要的文本补丁。无法读取 Git 暂存区时检查失败。

在仓库根目录执行，无需安装第三方 Python 包：

```bash
python3 scripts/validate_structure.py
python3 -m unittest discover -s scripts -p 'test_*.py'
git diff --check
```

结构检查覆盖目录、命名、模板配对、README、协作规则、模板与操作指南中的本地链接，以及部分暂存文件风险。它不验证技术结论或代替敏感信息检查。提交前再检查 `git status --short` 和 `git diff --cached --check`，避免漏掉新增文件。
