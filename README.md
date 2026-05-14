# 🔍 JSON Schema Analyzer

<p align="center">
  <b>轻量级JSON数据结构分析器 - 生成统计摘要和JSON Schema</b>
</p>

<p align="center">
  <a href="#简体中文">简体中文</a> |
  <a href="#繁體中文">繁體中文</a> |
  <a href="#english">English</a>
</p>

---

## 🎉 项目介绍

**JSON Schema Analyzer** 是一个轻量级、高效的命令行工具，专为开发者设计，用于深入分析JSON文件的数据结构。无论您是数据工程师、后端开发者还是API设计师，这个工具都能帮助您快速理解JSON数据的模式、生成JSON Schema验证规范，并发现数据中的潜在问题。

### 💡 灵感来源

在日常开发中，我们经常需要处理各种JSON数据——API响应、配置文件、日志数据等。理解这些数据的确切结构通常需要手动检查，耗时且容易出错。JSON Schema Analyzer 应运而生，它可以自动分析JSON数据的完整结构，生成详细的统计报告，甚至直接输出符合JSON Schema标准的验证规范。

### ✨ 自研差异化亮点

- 🚀 **纯Python标准库实现** - 零第三方依赖，开箱即用
- 📊 **智能数据推断** - 自动识别数据类型、范围、长度等统计信息
- 🎯 **JSON Schema生成** - 一键生成符合draft-07标准的Schema
- 📁 **批量处理能力** - 支持递归分析整个目录的JSON文件
- 🌈 **多语言友好** - 完美支持中文等非ASCII字符
- ⚡ **高性能** - 优化的递归算法，轻松处理深层嵌套结构

---

## ✨ 核心特性

| 特性 | 描述 | 状态 |
|------|------|------|
| 🔍 **数据结构分析** | 递归解析嵌套对象和数组，生成完整的结构树 | ✅ |
| 📈 **统计摘要** | 统计字段类型、出现次数、数值范围、字符串长度等 | ✅ |
| 📝 **JSON Schema生成** | 自动生成符合draft-07标准的JSON Schema | ✅ |
| 📂 **批量分析** | 支持单个文件或整个目录的递归分析 | ✅ |
| 🎨 **多种输出格式** | 支持美观JSON和紧凑格式输出 | ✅ |
| 🔧 **高度可配置** | 可自定义样本数量、递归深度等参数 | ✅ |
| 🧪 **完整测试覆盖** | 包含全面的单元测试套件 | ✅ |

---

## 🚀 快速开始

### 环境要求

- **Python**: 3.7 或更高版本
- **操作系统**: Windows / macOS / Linux

### 安装步骤

#### 方式一：直接下载使用（推荐）

```bash
# 克隆仓库
git clone https://github.com/gitstq/jsonschema-analyzer.git
cd jsonschema-analyzer

# 直接运行
python jsonschema_analyzer.py --help
```

#### 方式二：通过 pip 安装

```bash
pip install -e .
```

#### 方式三：作为命令行工具安装

```bash
python setup.py install
```

### 快速运行

```bash
# 分析单个JSON文件
python jsonschema_analyzer.py examples/sample_data.json

# 生成JSON Schema
python jsonschema_analyzer.py examples/sample_data.json --schema

# 详细输出（包含数据摘要）
python jsonschema_analyzer.py examples/sample_data.json -v

# 分析整个目录
python jsonschema_analyzer.py ./data_folder --recursive

# 保存结果到文件
python jsonschema_analyzer.py data.json -o analysis_result.json
```

---

## 📖 详细使用指南

### 命令行参数

```
usage: jsonschema_analyzer.py [-h] [-o OUTPUT] [-f {json,compact}] [-s] [-v]
                              [-r | --no-recursive] [--max-samples MAX_SAMPLES]
                              [--max-depth MAX_DEPTH] [--version]
                              path

🔍 JSON Schema Analyzer - 轻量级JSON数据结构分析器

positional arguments:
  path                  JSON文件或目录路径

optional arguments:
  -h, --help            显示帮助信息
  -o, --output OUTPUT   输出文件路径
  -f, --format {json,compact}
                        输出格式 (默认: json)
  -s, --schema          生成JSON Schema
  -v, --verbose         详细输出
  -r, --recursive       递归分析子目录 (默认启用)
  --no-recursive        不递归分析子目录
  --max-samples MAX_SAMPLES
                        每个字段最大样本数 (默认: 5)
  --max-depth MAX_DEPTH
                        最大递归深度 (默认: 20)
  --version             显示版本信息
```

### 典型使用场景

#### 场景1：API响应数据分析

```bash
# 分析API响应，了解数据结构
python jsonschema_analyzer.py api_response.json -v

# 生成Schema用于API文档
python jsonschema_analyzer.py api_response.json --schema -o api_schema.json
```

#### 场景2：批量数据质量检查

```bash
# 分析整个数据目录
python jsonschema_analyzer.py ./data --recursive -o data_analysis.json
```

#### 场景3：配置文件验证

```bash
# 生成配置Schema用于后续验证
python jsonschema_analyzer.py config.json --schema -o config_schema.json
```

---

## 💡 设计思路与迭代规划

### 技术选型原因

- **Python标准库**: 使用 `json`、`argparse`、`pathlib` 等标准库，确保零依赖、高兼容性
- **递归分析**: 采用深度优先递归策略，高效处理任意层级的嵌套结构
- **类型推断**: 基于Python类型系统，准确识别int/float/string/boolean/null/array/object

### 后续功能迭代计划

- [ ] 支持 JSON Lines 格式 (.jsonl)
- [ ] 添加数据一致性检查（检测同一字段的多种类型）
- [ ] 支持导出为 TypeScript 接口定义
- [ ] 添加可视化报告（HTML格式）
- [ ] 支持自定义Schema模板
- [ ] 添加数据采样和去重功能

### 社区贡献方向

我们欢迎以下类型的贡献：
- 🐛 Bug修复
- ✨ 新功能提案
- 📚 文档改进
- 🌍 多语言翻译
- 🧪 测试用例补充

---

## 📦 打包与部署指南

### 构建分发包

```bash
# 清理并构建
make clean
make build

# 生成的文件在 dist/ 目录
# - jsonschema-analyzer-1.0.0.tar.gz
# - jsonschema-analyzer-1.0.0-py3-none-any.whl
```

### 本地安装

```bash
pip install dist/jsonschema_analyzer-1.0.0-py3-none-any.whl
```

### 上传到 PyPI（维护者）

```bash
python -m twine upload dist/*
```

---

## 🤝 贡献指南

### 提交规范

我们使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` Bug修复
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

### Issue反馈

提交Issue时请包含：
1. 问题描述
2. 复现步骤
3. 期望行为
4. 实际行为
5. 环境信息（Python版本、操作系统）

---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

<p align="center">
  Made with ❤️ by AI Developer
</p>

---

# 繁體中文

## 🎉 項目介紹

**JSON Schema Analyzer** 是一個輕量級、高效的命令列工具，專為開發者設計，用於深入分析JSON檔案的資料結構。

### ✨ 核心特性

- 🔍 **資料結構分析** - 遞迴解析嵌套物件和陣列
- 📈 **統計摘要** - 統計欄位類型、出現次數、數值範圍等
- 📝 **JSON Schema生成** - 自動生成符合draft-07標準的Schema
- 📂 **批次分析** - 支援單個檔案或整個目錄的遞迴分析
- 🚀 **純Python標準庫** - 零第三方依賴

### 🚀 快速開始

```bash
# 分析單個JSON檔案
python jsonschema_analyzer.py examples/sample_data.json

# 生成JSON Schema
python jsonschema_analyzer.py examples/sample_data.json --schema

# 詳細輸出
python jsonschema_analyzer.py examples/sample_data.json -v
```

---

# English

## 🎉 Introduction

**JSON Schema Analyzer** is a lightweight, efficient command-line tool designed for developers to deeply analyze JSON file data structures.

### ✨ Key Features

- 🔍 **Data Structure Analysis** - Recursively parse nested objects and arrays
- 📈 **Statistical Summary** - Count field types, occurrences, value ranges, etc.
- 📝 **JSON Schema Generation** - Auto-generate draft-07 compliant schemas
- 📂 **Batch Analysis** - Support single file or entire directory recursive analysis
- 🚀 **Pure Python Standard Library** - Zero third-party dependencies

### 🚀 Quick Start

```bash
# Analyze a single JSON file
python jsonschema_analyzer.py examples/sample_data.json

# Generate JSON Schema
python jsonschema_analyzer.py examples/sample_data.json --schema

# Verbose output
python jsonschema_analyzer.py examples/sample_data.json -v
```

---

## 🔗 Links

- **GitHub Repository**: https://github.com/gitstq/jsonschema-analyzer
- **Issue Tracker**: https://github.com/gitstq/jsonschema-analyzer/issues
- **License**: [MIT](LICENSE)
