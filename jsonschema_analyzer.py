#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JSON Schema Analyzer - 轻量级JSON数据结构分析器

一个强大的命令行工具，用于分析JSON文件的数据结构，
生成统计摘要、数据模式推断和JSON Schema。

Author: AI Developer
License: MIT
Version: 1.0.0
"""

import argparse
import json
import os
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Union


class JSONSchemaAnalyzer:
    """JSON数据结构分析器核心类"""

    def __init__(self, max_samples: int = 5, max_depth: int = 20):
        self.max_samples = max_samples
        self.max_depth = max_depth
        self.stats = {}

    def analyze_file(self, file_path: str) -> Dict[str, Any]:
        """分析单个JSON文件"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return self._analyze_value(data, "root")
        except json.JSONDecodeError as e:
            raise ValueError(f"无效的JSON文件 '{file_path}': {e}")
        except Exception as e:
            raise RuntimeError(f"读取文件 '{file_path}' 时出错: {e}")

    def analyze_directory(self, dir_path: str, recursive: bool = True) -> Dict[str, Any]:
        """分析目录中的所有JSON文件"""
        results = {}
        path = Path(dir_path)

        if recursive:
            json_files = list(path.rglob("*.json"))
        else:
            json_files = list(path.glob("*.json"))

        if not json_files:
            print(f"⚠️  在 '{dir_path}' 中未找到JSON文件")
            return results

        print(f"📁 找到 {len(json_files)} 个JSON文件")

        for json_file in json_files:
            file_path = str(json_file)
            relative_path = json_file.relative_to(path)
            print(f"  🔍 分析: {relative_path}")
            try:
                results[str(relative_path)] = self.analyze_file(file_path)
            except Exception as e:
                print(f"  ❌ 错误: {e}")
                continue

        return results

    def _analyze_value(self, value: Any, path: str, depth: int = 0) -> Dict[str, Any]:
        """递归分析值并返回统计信息"""
        if depth > self.max_depth:
            return {"type": "max_depth_exceeded", "path": path}

        value_type = self._get_type_name(value)

        if value is None:
            return {
                "type": "null",
                "path": path,
                "count": 1,
                "null_count": 1
            }

        elif isinstance(value, bool):
            return {
                "type": "boolean",
                "path": path,
                "count": 1,
                "true_count": 1 if value else 0,
                "false_count": 0 if value else 1
            }

        elif isinstance(value, (int, float)):
            return {
                "type": "number" if isinstance(value, float) else "integer",
                "path": path,
                "count": 1,
                "min": value,
                "max": value,
                "sum": value,
                "samples": [value]
            }

        elif isinstance(value, str):
            return {
                "type": "string",
                "path": path,
                "count": 1,
                "min_length": len(value),
                "max_length": len(value),
                "samples": [value] if len(value) <= 100 else [value[:100] + "..."]
            }

        elif isinstance(value, list):
            return self._analyze_array(value, path, depth)

        elif isinstance(value, dict):
            return self._analyze_object(value, path, depth)

        return {"type": "unknown", "path": path, "count": 1}

    def _analyze_array(self, arr: List[Any], path: str, depth: int) -> Dict[str, Any]:
        """分析数组"""
        result = {
            "type": "array",
            "path": path,
            "count": 1,
            "length": len(arr),
            "min_length": len(arr),
            "max_length": len(arr),
            "item_types": set(),
            "items": []
        }

        if not arr:
            result["item_types"] = ["empty"]
            return result

        # 分析数组项
        for i, item in enumerate(arr[:self.max_samples]):
            item_analysis = self._analyze_value(item, f"{path}[{i}]", depth + 1)
            result["item_types"].add(item_analysis["type"])
            if i == 0:
                result["items"].append(item_analysis)

        result["item_types"] = list(result["item_types"])
        return result

    def _analyze_object(self, obj: Dict[str, Any], path: str, depth: int) -> Dict[str, Any]:
        """分析对象"""
        result = {
            "type": "object",
            "path": path,
            "count": 1,
            "properties": {},
            "required": list(obj.keys()),
            "property_count": len(obj)
        }

        for key, value in obj.items():
            property_path = f"{path}.{key}" if path != "root" else key
            result["properties"][key] = self._analyze_value(value, property_path, depth + 1)

        return result

    def _get_type_name(self, value: Any) -> str:
        """获取值的类型名称"""
        if value is None:
            return "null"
        elif isinstance(value, bool):
            return "boolean"
        elif isinstance(value, int):
            return "integer"
        elif isinstance(value, float):
            return "number"
        elif isinstance(value, str):
            return "string"
        elif isinstance(value, list):
            return "array"
        elif isinstance(value, dict):
            return "object"
        return "unknown"

    def generate_json_schema(self, analysis: Dict[str, Any], title: str = "Generated Schema") -> Dict[str, Any]:
        """从分析结果生成JSON Schema"""
        schema = {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "title": title,
            "type": "object"
        }

        if analysis.get("type") == "object":
            schema["properties"] = {}
            required = []

            for prop_name, prop_analysis in analysis.get("properties", {}).items():
                schema["properties"][prop_name] = self._convert_to_schema(prop_analysis)
                if prop_analysis.get("count", 0) > 0:
                    required.append(prop_name)

            if required:
                schema["required"] = required

        return schema

    def _convert_to_schema(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """将分析结果转换为JSON Schema格式"""
        type_name = analysis.get("type", "string")

        if type_name == "null":
            return {"type": "null"}

        elif type_name == "boolean":
            return {"type": "boolean"}

        elif type_name in ["integer", "number"]:
            schema = {"type": type_name}
            if "min" in analysis:
                schema["minimum"] = analysis["min"]
            if "max" in analysis:
                schema["maximum"] = analysis["max"]
            return schema

        elif type_name == "string":
            schema = {"type": "string"}
            if "min_length" in analysis:
                schema["minLength"] = analysis["min_length"]
            if "max_length" in analysis:
                schema["maxLength"] = analysis["max_length"]
            return schema

        elif type_name == "array":
            schema = {"type": "array"}
            if analysis.get("items"):
                schema["items"] = self._convert_to_schema(analysis["items"][0])
            return schema

        elif type_name == "object":
            schema = {"type": "object", "properties": {}}
            for prop_name, prop_analysis in analysis.get("properties", {}).items():
                schema["properties"][prop_name] = self._convert_to_schema(prop_analysis)
            if analysis.get("required"):
                schema["required"] = analysis["required"]
            return schema

        return {"type": "string"}

    def merge_analyses(self, analyses: List[Dict[str, Any]]) -> Dict[str, Any]:
        """合并多个分析结果"""
        if not analyses:
            return {}

        if len(analyses) == 1:
            return analyses[0]

        # 合并对象类型的分析
        merged = {
            "type": "object",
            "path": "root",
            "count": len(analyses),
            "properties": defaultdict(lambda: {"type": set(), "count": 0, "samples": []})
        }

        for analysis in analyses:
            if analysis.get("type") == "object":
                for prop_name, prop_analysis in analysis.get("properties", {}).items():
                    prop_entry = merged["properties"][prop_name]
                    prop_entry["type"].add(prop_analysis.get("type", "unknown"))
                    prop_entry["count"] += prop_analysis.get("count", 0)

        # 转换集合为列表
        for prop_name in merged["properties"]:
            merged["properties"][prop_name]["type"] = list(merged["properties"][prop_name]["type"])

        merged["properties"] = dict(merged["properties"])
        return merged


def format_output(analysis: Dict[str, Any], format_type: str = "json") -> str:
    """格式化输出"""
    if format_type == "json":
        return json.dumps(analysis, indent=2, ensure_ascii=False)
    elif format_type == "compact":
        return json.dumps(analysis, ensure_ascii=False)
    else:
        return json.dumps(analysis, indent=2, ensure_ascii=False)


def print_summary(analysis: Dict[str, Any], verbose: bool = False):
    """打印分析摘要"""
    print("\n" + "=" * 60)
    print("📊 JSON数据结构分析报告")
    print("=" * 60)

    def print_stats(data: Dict[str, Any], indent: int = 0):
        prefix = "  " * indent
        type_name = data.get("type", "unknown")
        path = data.get("path", "")

        if type_name == "object":
            props = data.get("properties", {})
            print(f"{prefix}📁 {path or 'root'} (对象, {len(props)} 个属性)")
            if verbose:
                for prop_name, prop_data in props.items():
                    print_stats(prop_data, indent + 1)

        elif type_name == "array":
            length = data.get("length", 0)
            item_types = data.get("item_types", [])
            print(f"{prefix}📋 {path} (数组, {length} 项, 类型: {', '.join(item_types)})")

        elif type_name == "string":
            min_len = data.get("min_length", 0)
            max_len = data.get("max_length", 0)
            print(f"{prefix}📝 {path} (字符串, 长度: {min_len}-{max_len})")

        elif type_name in ["integer", "number"]:
            min_val = data.get("min", 0)
            max_val = data.get("max", 0)
            print(f"{prefix}🔢 {path} ({type_name}, 范围: {min_val}-{max_val})")

        elif type_name == "boolean":
            print(f"{prefix}☑️  {path} (布尔值)")

        elif type_name == "null":
            print(f"{prefix}⚪ {path} (null)")

    print_stats(analysis)
    print("=" * 60)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="🔍 JSON Schema Analyzer - 轻量级JSON数据结构分析器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s data.json                    # 分析单个文件
  %(prog)s ./data_folder                # 分析目录中的所有JSON文件
  %(prog)s data.json --schema           # 生成JSON Schema
  %(prog)s data.json --format compact   # 紧凑格式输出
  %(prog)s data.json -v                 # 详细输出
        """
    )

    parser.add_argument("path", help="JSON文件或目录路径")
    parser.add_argument("-o", "--output", help="输出文件路径")
    parser.add_argument("-f", "--format", choices=["json", "compact"],
                        default="json", help="输出格式 (默认: json)")
    parser.add_argument("-s", "--schema", action="store_true",
                        help="生成JSON Schema")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="详细输出")
    parser.add_argument("-r", "--recursive", action="store_true", default=True,
                        help="递归分析子目录 (默认启用)")
    parser.add_argument("--no-recursive", dest="recursive", action="store_false",
                        help="不递归分析子目录")
    parser.add_argument("--max-samples", type=int, default=5,
                        help="每个字段最大样本数 (默认: 5)")
    parser.add_argument("--max-depth", type=int, default=20,
                        help="最大递归深度 (默认: 20)")
    parser.add_argument("--version", action="version", version="%(prog)s 1.0.0")

    args = parser.parse_args()

    # 初始化分析器
    analyzer = JSONSchemaAnalyzer(
        max_samples=args.max_samples,
        max_depth=args.max_depth
    )

    try:
        input_path = Path(args.path)

        if not input_path.exists():
            print(f"❌ 错误: 路径 '{args.path}' 不存在")
            sys.exit(1)

        # 执行分析
        if input_path.is_file():
            print(f"🔍 分析文件: {input_path}")
            analysis = analyzer.analyze_file(str(input_path))
            results = {str(input_path): analysis}
        else:
            print(f"🔍 分析目录: {input_path}")
            results = analyzer.analyze_directory(str(input_path), args.recursive)
            if not results:
                sys.exit(1)
            # 合并所有分析结果
            analysis = analyzer.merge_analyses(list(results.values()))

        # 生成JSON Schema
        if args.schema:
            schema = analyzer.generate_json_schema(analysis)
            output = format_output(schema, args.format)
        else:
            output = format_output(analysis, args.format)

        # 输出结果
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(output)
            print(f"✅ 结果已保存到: {args.output}")
        else:
            print("\n📋 分析结果:")
            print(output)

        # 打印摘要
        if args.verbose:
            print_summary(analysis, verbose=True)

        print("\n✨ 分析完成!")

    except KeyboardInterrupt:
        print("\n⚠️  操作已取消")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
