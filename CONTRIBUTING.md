# 🤝 贡献指南

感谢您考虑为 JSON Schema Analyzer 做出贡献！

## 如何贡献

### 报告 Bug

如果您发现了 Bug，请通过 GitHub Issues 报告，并包含以下信息：

- 问题的清晰描述
- 复现步骤
- 期望的行为
- 实际的行为
- 环境信息（Python版本、操作系统）
- 相关的代码片段或错误日志

### 提交功能请求

我们欢迎新功能的建议！请通过 GitHub Issues 提交，并描述：

- 功能的用途
- 预期的行为
- 可能的实现方式（如果您有想法）

### 提交代码

1. Fork 这个仓库
2. 创建您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'feat: 添加某个功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个 Pull Request

### 代码规范

- 遵循 PEP 8 风格指南
- 添加适当的注释和文档字符串
- 为新功能添加测试用例
- 确保所有测试通过

### 提交信息规范

我们使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` Bug修复
- `docs:` 文档更新
- `style:` 代码格式（不影响代码含义的更改）
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建过程或辅助工具的变动

示例：
```
feat: 添加对 JSON Lines 格式的支持

- 实现 .jsonl 文件解析
- 添加相关测试用例
- 更新文档
```

## 开发环境设置

```bash
# 克隆仓库
git clone https://github.com/gitstq/jsonschema-analyzer.git
cd jsonschema-analyzer

# 安装开发依赖
pip install -e .
pip install pytest pytest-cov black flake8 mypy

# 运行测试
make test

# 代码检查
make lint

# 代码格式化
make format
```

## 行为准则

- 使用友好和包容的语言
- 尊重不同的观点和经验
- 优雅地接受建设性批评
- 关注对社区最有利的事情
- 对其他社区成员表示同理心

## 许可证

通过贡献您的代码，您同意将其在 MIT 许可证下发布。
