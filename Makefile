.PHONY: help install test lint format clean build run-example

# 默认目标
help:
	@echo "JSON Schema Analyzer - 可用命令:"
	@echo ""
	@echo "  make install      - 安装依赖"
	@echo "  make test         - 运行测试"
	@echo "  make lint         - 代码检查"
	@echo "  make format       - 代码格式化"
	@echo "  make clean        - 清理构建文件"
	@echo "  make build        - 构建分发包"
	@echo "  make run-example  - 运行示例"
	@echo ""

# 安装依赖
install:
	pip install -e .
	pip install pytest pytest-cov black flake8 mypy

# 运行测试
test:
	pytest -v --cov=jsonschema_analyzer --cov-report=html --cov-report=term

# 代码检查
lint:
	flake8 jsonschema_analyzer.py --max-line-length=100
	mypy jsonschema_analyzer.py --ignore-missing-imports

# 代码格式化
format:
	black jsonschema_analyzer.py test_jsonschema_analyzer.py --line-length=100

# 清理构建文件
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	rm -rf htmlcov/
	rm -f .coverage
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete

# 构建分发包
build: clean
	python setup.py sdist bdist_wheel

# 运行示例
run-example:
	python jsonschema_analyzer.py examples/sample_data.json -v

# 生成Schema示例
run-schema:
	python jsonschema_analyzer.py examples/sample_data.json --schema -o output_schema.json
	@echo "Schema已保存到 output_schema.json"
