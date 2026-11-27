# Paper Reader Skill 📚

**一个基于 Agent Skills 的四阶段科研论文阅读工作流**  
*A four-stage academic paper reading workflow for AI agents.*

[English](README_EN.md) · [使用示例](examples/usage-prompts.md) · [项目设计](docs/design.md) · [参与贡献](CONTRIBUTING.md) · [更新日志](CHANGELOG.md)

> **当前版本：v0.1.0（初始开源版本）**。这是一套可复用的阅读指令，不是独立的 PDF 解析软件或论文数据库。输出质量取决于模型能力、论文是否可读及工具权限；真实论文上的系统性质量测试仍需进行。

## 为什么做这个 Skill？

普通“总结这篇论文”往往把研究动机、公式、实验和局限混在一起。本项目将论文阅读拆成相对独立的四个阶段，让读者先建立全局框架，再检查实验证据，之后深入公式，最后思考可验证的改进方向。

**核心设计原则**：先理解、再质疑；先直觉、再公式；原文证据、推断和建议必须区分。

## 四种阅读模式

| 模式 | 目标 | 输出重点 |
| --- | --- | --- |
| ① 第一遍速览 | 快速建立全局认知 | 研究问题、背景、方法、贡献、结论、3 道自测题 |
| ② 第二遍图表精读 | 看懂论文怎样论证 | 关键图表、实验、消融、相关工作、完整证据链 |
| ③ 第三遍逐段精读 | 深入理解方法和公式 | 逐节解释、变量/推导、设计动机；输入“继续”才进入下一节 |
| ④ 论文不足与创新点 | 将阅读转化为研究启发 | 局限性分级、可行改进、基线和消融实验方案 |

四种模式可以按需要单独启动，不要求依次执行。若只说“帮我读论文”，默认从第一遍开始。

## 快速开始（Codex 等支持 Agent Skills 的客户端）

### 方案 A：通过 Skills CLI 安装

安装 Node.js 后，发布 GitHub 仓库即可使用下面的命令（将 `YOUR_USERNAME` 替换成真实仓库所有者）：

```bash
npx skills add YOUR_USERNAME/paper-reader-skill
```

CLI 会按交互选项安装到支持的 Agent。注意：这是 **GitHub 仓库发布之后**才可使用的命令。CLI 的兼容客户端和安装选项以 [skills.sh 文档](https://www.skills.sh/docs/cli)为准。

### 方案 B：Windows 手动安装（Codex）

将包含 `SKILL.md`、`agents/`、`references/` 的 `paper-reader` 文件夹放入：

```text
%USERPROFILE%\.agents\skills\paper-reader\
```

重启 Codex 或新开会话，输入：

```text
$paper-reader 请先对这篇论文进行第一遍速览。
```

如果没有识别，检查 `SKILL.md` 是否位于 `paper-reader/` 文件夹的**直接下一级**，而不是被多层目录包裹。参见 [安装与发布指南](docs/publishing.md)。

## 使用示例

在 Codex 中给出**可读取的论文 PDF 路径**或提供论文原文后，试试：

```text
$paper-reader 阅读这篇论文。第一遍速览，不要逐公式讲解。
```

```text
$paper-reader 进行第二遍。重点解释 Figure 2、Table 3 和消融实验。
```

```text
$paper-reader 从第 3.1 节开始第三遍精读，只讲一个小节；等我说“继续”。
```

```text
$paper-reader 基于论文真实的实验限制，提出一个工作量可控、可验证的改进方向。
```

更多场景：[examples/usage-prompts.md](examples/usage-prompts.md)。

## 在 ChatGPT 网页版中使用

不支持原生上传 Skills 的账户，可以使用 **ChatGPT 项目指令 + 知识文件**来复用同样的四种工作流：将 `SKILL.md` 的核心规则设为项目指令，将四份 `references/*.md` 上传为项目文件。**这只是指令复用方案，不等于原生安装 Agent Skill。** 详情见 [ChatGPT 项目配置](docs/chatgpt-project.md)。

## 如何避免论文阅读中的错误

- **先获取论文原文**。无法读取 PDF、图表或公式时，明确说明范围，不能从题目猜内容。
- **证据分层**：`【原文明确】`、`【合理推断】`、`【我的建议】`、`【待核实】`。
- **可以核对的引用**：尽量标注原文章节、图号、表号、公式号；不编造出处。
- **对图表认真阅读**：如果只能读到提取文本而看不到曲线/坐标，不应假装已看图。
- **不自动读取 Zotero 选中文献**：除非运行环境有明确可用的相应工具或连接。
- **尊重版权与隐私**：不要把无权发布的论文 PDF、未公开实验资料或私有数据提交到本仓库。

## 项目结构

```text
paper-reader-skill/
├── SKILL.md                     # 核心技能入口
├── agents/openai.yaml            # 展示信息及调用策略
├── references/                  # 四种阅读模式
│   ├── 01-first-pass.md
│   ├── 02-second-pass.md
│   ├── 03-third-pass.md
│   └── 04-research-ideas.md
├── examples/usage-prompts.md    # 可复制的使用指令
├── docs/                        # 原理、安装和发布指南
├── scripts/validate_skill.py    # 标准库静态结构检查
└── .github/workflows/validate.yml # GitHub Actions 自动检查
```

## 验证与贡献

本仓库包含不依赖第三方 Python 库的**静态校验**，检查必要文件、前置信息、引用路径和基础配置：

```bash
python scripts/validate_skill.py
```

静态校验通过 **不代表** 已验证真实论文的阅读质量。建议根据 [测试清单](docs/testing.md) 进行人工案例评估，欢迎提交 Issue / Pull Request；贡献步骤见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 路线图

- [x] v0.1.0：四模式工作流、原文证据纪律、双语 README、自动结构检查
- [ ] v0.2.0：基于公开可分发材料的真实论文测试与错例集
- [ ] v0.3.0：更精确的公式/图表核对工作流与多论文比较模式（需需求验证）
- [ ] 后续：根据用户反馈探索 Zotero 适配（不保证直接读取 Zotero）

## 开源许可

使用 [MIT License](LICENSE)。这是社区项目，**不是 OpenAI 官方产品**；Agent Skills 的平台兼容性由相应客户端决定。
