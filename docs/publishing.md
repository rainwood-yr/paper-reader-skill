# 从本地仓库发布到 GitHub

本文所有 `YOUR_USERNAME` 为示例占位符，不能原样当成你的账号。

## 推荐：网页端发布（适合第一次开源）

1. 在 [GitHub 新建仓库](https://github.com/new)，名称：`paper-reader-skill`。
2. Visibility 选择 **Public**。
3. 因为本项目包内已有 `README.md`、`.gitignore` 与 `LICENSE`，创建仓库时**不要额外勾选初始化 README / .gitignore / license**，避免重复和冲突。
4. 创建后选择 **uploading an existing file**，上传压缩包解压后的**项目文件**（不是上传 ZIP 本身）。确保 GitHub 根目录直接看到 `SKILL.md`。
5. 检查 `README.md` 是否正常展示中文，`references/` 和 `agents/` 是否完整。
6. 将 About 描述设置为：`A four-stage academic paper reading skill for AI agents: overview, evidence, equations, and research ideas.`
7. 添加 Topics：`agent-skills`, `paper-reading`, `academic-research`, `codex`, `ai-research`, `open-source`。
8. 编辑 README 中 `YOUR_USERNAME` 为实际账户名；检查 `LICENSE` 中的著作权声明是否符合你的署名意愿。
9. 在 Actions 检查 `Validate Skill` 工作流运行结果。
10. 有至少一轮真实 PDF 测试后，可在 Releases 发布 `v0.1.0` 标签。

## 可选：Git 命令行发布

在解压后的项目文件夹中打开 PowerShell：

```powershell
git init
git add .
git commit -m "chore: initial open-source release"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/paper-reader-skill.git
git push -u origin main
```

上面的命令**假设**你已经在 GitHub 创建了同名的空公开仓库，并已配置 Git 身份与认证。它们不会自动新建远程仓库。

## 分享与安装

GitHub 仓库发布并确认能访问后，访客可使用：

```bash
npx skills add YOUR_USERNAME/paper-reader-skill
```

skills.sh 是公开的 Skills 发现与安装生态，但仓库公开 **不保证**马上上榜或被平台自动收录。安装 CLI 的安装记录可能影响展示，具体以平台当前规则为准。查看 [skills.sh 文档](https://www.skills.sh/docs)。

## 发布前隐私检查

- 不上传个人微信、邮箱、学生证、账号令牌、许可证秘钥或隐私路径。
- 不上传无授权论文全文、实验数据、导师未公开资料。
- 贡献示例只用公开可分享或自拟的材料，并明确标明其性质。
- GitHub 仓库里的提交历史也可能留下误提交的信息；提交前先检查。

发布步骤与自测详见 [测试指南](testing.md)。
