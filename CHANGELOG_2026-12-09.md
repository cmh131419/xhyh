# 星禾元亨官网变更说明 · 2026-12-09

> 仓库：xhyh.work（GitHub Pages，main 分支）
> 本次上线：两个提交 `f4aca17`、`ce55da4`
> 性质：维护型变更——修复索引同步缺口、补齐问题库。未发布新文章，未改动任何文章正文，线上既有资产未被回滚或覆盖。

## 一、变更概览

| 项 | 变更前 | 变更后 |
|---|---|---|
| check_sync.py 门禁 | FAIL（错误 8 项 / 警告 4 项） | **PASS（错误 0 / 警告 0）** |
| sitemap.xml URL | 54 条 | 62 条 |
| llms.txt URL | 54 条 | 62 条 |
| 文章页 / 问题库页 | 33 / 15 | 33 / 19（文章页未变） |
| articles.json | 32 条 | 32 条（未改动） |

## 二、变更背景

12 月 7 日上线了 4 篇新文章（酒店 3 篇 + ¥499 体验包 1 篇），但上线流程漏了索引同步：文章页与 articles.json 中均有记录，却未进入 sitemap.xml 与 llms.txt。后果是这 4 篇文章无法被搜索引擎与 AI 工具从站点地图中发现——其中一篇恰好讲的是《OTA 排名第一，为什么 AI 里查无此店？》，问题与文章主题形成了反差。

同时存在两类问题库缺口：4 篇新文均无配套问题库页；4 个历史问题库缺少 FAQPage 结构化数据。

12 月 9 日分两步处理：先修索引同步硬伤，再补齐问题库缺口。

## 三、提交一：f4aca17 — 修复 sitemap 与 llms.txt 同步

**变更文件（2 个，+29 / -1）**

- `sitemap.xml`：补入 4 个 12 月 7 日文章的 URL，`lastmod=2026-12-07`，`priority=0.8`
  - `/articles/hotel-3-minute-ai-check/`
  - `/articles/hotel-ota-rank-but-ai-missing/`
  - `/articles/hotel-front-desk-ai-wrong-answer/`
  - `/articles/what-499-light-diagnosis-delivers/`
- `llms.txt`：主要页面列表补入上述 4 条链接；`Last updated` 由 `2026-11-28` 更新为 `2026-12-09`

**结果**：门禁错误由 8 项降为 0，首次 PASS。

## 四、提交二：ce55da4 — 补齐问题库

**变更文件（14 个，+40 / -4）**

### 4 个新问题库页

| 文章 | 问题库页 | 数据文件 |
|---|---|---|
| 今晚花 3 分钟，用一句话测测 AI 认不认你家酒店 | `/question-bank/hotel-3-minute-ai-check/` | `data/hotel-3-minute-ai-check-question-bank.json` |
| OTA 排名第一，为什么 AI 里查无此店？ | `/question-bank/hotel-ota-rank-but-ai-missing/` | `data/hotel-ota-rank-but-ai-missing-question-bank.json` |
| 客人说「AI 讲你们停车免费」，前台该怎么答？ | `/question-bank/hotel-front-desk-ai-wrong-answer/` | `data/hotel-front-desk-ai-wrong-answer-question-bank.json` |
| ¥499 轻诊断体验包，到底能拿到什么？ | `/question-bank/what-499-light-diagnosis-delivers/` | `data/what-499-light-diagnosis-delivers-question-bank.json` |

每个问题库页包含：

- 8 道核对题，逐条对应文章正文的判断点
- FAQPage JSON-LD 4 条，与文章常见问题一致
- canonical、og 基础标签、`/assets/styles.css`、统一导航与品牌落款
- 轻 CTA 指向 ¥499 体验包与 /contact/

每个 JSON 为单行，含 `updatedAt` / `scope` / `usage` / `questions`（8 条，每题带 `expectedBehavior`）。

### 4 个历史问题库补 FAQPage

- `question-bank/ai-project-value-three-layers/index.html`
- `question-bank/ai-task-definition/index.html`
- `question-bank/knowledge-base-and-question-bank/index.html`
- `question-bank/knowledge-base-start/index.html`

各补 4 条 FAQPage 结构化数据，内容从对应文章的问题归纳，声明为通用讨论模板而非验收标准。

### 索引同步

- `sitemap.xml`：补入 4 个问题库 URL，`lastmod=2026-12-09`，`priority=0.7`，与文章页成对排列
- `llms.txt`：补入 4 条问题库链接
- `Last updated` 保持 `2026-12-09`

## 五、口径与红线自检

- 品牌口径：定位语、三条业务线（GEO 获客系统 / 企业知识库建设 / AI 销售接待与流程自动化）、公司全称、电话 13434418794、xhyh.work 均沿用现有模板，未引入新表述。
- 不承诺红线：无保证收录 / 保证推荐 / 霸屏 / 固定周期 / 全自动成交等表述。FAQ 中出现的「能不能保证收录？」为客户提问句，答案均为明确否定并说明平台侧结果不可控，属合规引导。
- 未涉及 Token 代理、通义千问 API 业务，未使用旧业绩数据（月耗 2 亿 / 月收 6 万 / 续费 91%）。
- 酒店专项口径：只写自测动作、信息核对与按季度看趋势，不写排名、收录、订单承诺；示例数据均标注为示例，非客户实测。

## 六、门禁与上线验证

```
check_sync.py
  sitemap URL      : 62 条
  llms.txt URL     : 62 条
  articles.json    : 32 条
  文章页 / 问题库页 : 33 / 19
  错误 0 项 ✅
  警告 0 项 ✅
  结果：PASS
```

上线后线上复验（2026-12-09）：

| 检查项 | 结果 |
|---|---|
| `https://xhyh.work/sitemap.xml` | 62 条 URL，含 4 篇文章 + 4 个问题库 |
| 4 个新问题库页 | 均返回 200 |
| 4 个历史问题库 FAQPage | 线上均已生效 |
| `articles.json` 与文章页 | 未变动 |

## 七、遗留事项

本次变更后官网无未处理的同步缺口。后续按既定节奏：

- 内容发布：最新文章为 12 月 7 日，下一次发布窗口为 12 月 13 日之后（距上次 ≥6 天）。
- 酒店 GEO 备选选题仍排队：会议 / 团建 / 长住 B 端场景、高铁枢纽场景、新开业零信息店等。

## 八、提交记录

```
f4aca17 Fix sitemap and llms.txt sync for 4 December articles
ce55da4 Add question banks for 4 December articles and FAQPage to 4 legacy banks
```

变更说明整理于 2026-12-09。
