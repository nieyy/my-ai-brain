# 产物管理与中英文模板索引

- 作者：聂愿愿（需求） / Codex（起草）
- 状态：Draft（待人工复核）
- 当前版本：v0.2

先找同一问题的已有文档，能接着写就保留原路径和历史。需要新文档时，按读者要回答的问题查表，参考一份相近实例，选一种语言起草。产品代码仍在源码仓库。

## 模板索引

下列目录都在 `docs/` 下。复制模板到成稿目录，填入实际内容，删除说明和无关的可选章节。未验证的必要事项保留并说明原因。

| 目的 | 模板 | 打开模板 | 成稿目录 |
|---|---|---|---|
| 先弄清事实、比较可行性 | 调研 | [中文](../templates/research-doc-template-zh.md) · [EN](../templates/research-doc-template-en.md) | [research/](../research/) |
| 讨论原理、取舍和不做什么 | 高层设计 | [中文](../templates/high-level-design-template-zh.md) · [EN](../templates/high-level-design-template-en.md) | [designs/](../designs/) |
| 交给实现者，明确接口、行为和判据 | 详细设计 | [中文](../templates/design-doc-template-zh.md) · [EN](../templates/design-doc-template-en.md) | [designs/](../designs/) |
| 评估按方案做完是否解决原问题 | 设计评估 | [中文](../templates/design-assessment-template-zh.md) · [EN](../templates/design-assessment-template-en.md) | [reviews/](../reviews/) |
| 从不同角色推演失败情形 | 对抗式评审 | [中文](../templates/adversarial-review-template-zh.md) · [EN](../templates/adversarial-review-template-en.md) | [reviews/](../reviews/) |
| 对照既定判据检查实现和证据 | 独立实现评审 | [中文](../templates/implementation-review-template-zh.md) · [EN](../templates/implementation-review-template-en.md) | [reviews/](../reviews/) |
| 明确谁如何执行、期望看到什么 | 测试执行方案 | [中文](../templates/test-execution-plan-template-zh.md) · [EN](../templates/test-execution-plan-template-en.md) | [test-plans/](../test-plans/) |
| 记录实际运行、失败、重试和结论 | 测试报告 | [中文](../templates/test-report-template-zh.md) · [EN](../templates/test-report-template-en.md) | [test-reports/](../test-reports/) |
| 解释故障为何发生、如何防止再发 | 根因分析 | [中文](../templates/rca-template-zh.md) · [EN](../templates/rca-template-en.md) | [rca/](../rca/) |
| 对照原始目标、设计与最终交付 | 交付复盘 | [中文](../templates/design-implementation-retrospective-template-zh.md) · [EN](../templates/design-implementation-retrospective-template-en.md) | [postmortems/](../postmortems/) |
| 说明有效做法如何在其他场景复用 | 工程实践 | [中文](../templates/engineering-practice-template-zh.md) · [EN](../templates/engineering-practice-template-en.md) | [runbooks/](../runbooks/) |

例如，修复重复扣费时，先在设计里写清「重试只扣一次」的判据。若需交给别人执行，再把触发方法编为测试用例 T01。报告沿用 T01，每次重试另记运行编号。只有需要解释故障机制时才单写 RCA；若要判断设计为何漏掉这种场景，则写交付复盘。

长测试只在[报告 §2](../templates/test-report-template-zh.md)维护当前作业检查点与运行明细；[计划](../templates/test-execution-plan-template-zh.md)只同步执行状态、未完成项与报告入口。

## 其他产物放哪里

- 可行性比较放在 [research/](../research/)；已经需要作选型决策，写明候选、取舍和改选条件，放在 [selections/](../selections/)。
- 跨里程碑的依赖、先后顺序和目标放在 [roadmaps/](../roadmaps/)；单个方案的实施步骤留在设计里。
- 针对特定源码版本解释调用和状态变化，放在 [code-walkthroughs/](../code-walkthroughs/)；面向最终用户的任务说明放在 [user-guides/](../user-guides/)；维护者反复执行的流程放在 [runbooks/](../runbooks/)。
- 无专用模板时按问题组织内容。现有分类都不合适时，先确认再加顶层目录或文档分类，不建杂物目录。空分类用 `.gitkeep` 保留。

## 命名与修订

1. 用编辑机器的本地日期（`date +%F`）命名新记录，例如 `YYYY-MM-DD-export-retry-zh.md`。主题用小写英文和短横线，语言选 `-zh` 或 `-en`。长期维护的操作指南可省略日期。模板按 `主题-template-zh.md` 和 `主题-template-en.md` 成对维护，两版的判据、步骤和边界要一致。
2. 初稿注明作者、日期、状态和版本，修订表从首版开始写版本、日期、实际作者与变更摘要。模板缺项时自行补齐。修订保留文件名和原创建日期，追加记录，当前版本与末行一致。补录旧事实要标明来源和补录日期，未知作者不猜测。
3. AI 起草先标 Draft，人工核对前不称已确认。文档状态与执行结果分开：一份草稿可以记录失败，一份定稿也不代表授权发布。历史文档不为统一格式批量重写。

## 证据和检查

原始日志保留在本地 `logs/`，有复用价值的脱敏文本补丁放在 `patches/`。正文写出足以复核的版本、条件、观察、结论和证据位置。不要写入凭据、私有端点、完整日志或数据转储。

使用相对链接，复制模板后按成稿位置核对。除模板外，分类下允许一层 `assets/` 存放必要的配图，按主题命名并从正文引用。核对图片和文字是否一致，检查图片内是否带有敏感信息。

在仓库根目录运行：

```bash
python3 scripts/validate_structure.py
python3 -m unittest discover -s scripts -p 'test_*.py'
git diff --check
git status --short
```

结构检查会提示非标准文件名，检查模板配对及部分暂存风险。它检查 README、协作规则、模板与操作指南中的内联相对路径，不核实锚点、外链、证据真实性或人工确认状态。另看新增文件，暂存后用 `git diff --cached --check` 复查。

## 借鉴来源与维护方式

首版参考 `mtsql_helper` 的 `d7d465d84` 快照，包括核心工程原则 v1.8、写作规范 v1.4、AI 辅助工程工作流 v1.5、产物目录和相关模板。此处按个人知识库的用途独立维护，不依赖来源仓库。以后只读对照差异，提取跨项目有效的部分，复核双语模板、目录与检查规则后记录新基线，不自动同步或反向写入。

第二次参考基线为 `8611efa60`。只提取通用判据、续跑规则及暂存检查，不引入专用工作流。模板顶部注释记录模板自身版本，生成文档时删除，不作为成稿历史。

## 修订记录

| 版本 | 日期 | 作者 | 摘要 |
|---|---|---|---|
| v0.1 | 2026-12-27 | Codex | 建立按用途选择模板和存放目录的索引，记录借鉴基线。 |
| v0.2 | 2027-01-01 | 聂愿愿 / Codex | 补充检查点分工与参考版本。 |
