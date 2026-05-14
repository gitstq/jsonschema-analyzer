#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JSON Schema Analyzer - 单元测试
"""

import json
import os
import tempfile
import unittest
from pathlib import Path

from jsonschema_analyzer import JSONSchemaAnalyzer, format_output, main


class TestJSONSchemaAnalyzer(unittest.TestCase):
    """测试JSON Schema Analyzer"""

    def setUp(self):
        """设置测试环境"""
        self.analyzer = JSONSchemaAnalyzer()
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        """清理测试环境"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def create_test_file(self, data, filename="test.json"):
        """创建测试JSON文件"""
        file_path = os.path.join(self.temp_dir, filename)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f)
        return file_path

    def test_analyze_simple_object(self):
        """测试分析简单对象"""
        data = {"name": "John", "age": 30}
        file_path = self.create_test_file(data)
        result = self.analyzer.analyze_file(file_path)

        self.assertEqual(result["type"], "object")
        self.assertIn("properties", result)
        self.assertIn("name", result["properties"])
        self.assertIn("age", result["properties"])
        self.assertEqual(result["properties"]["name"]["type"], "string")
        self.assertEqual(result["properties"]["age"]["type"], "integer")

    def test_analyze_nested_object(self):
        """测试分析嵌套对象"""
        data = {
            "user": {
                "name": "John",
                "address": {
                    "city": "Beijing",
                    "zip": "100000"
                }
            }
        }
        file_path = self.create_test_file(data)
        result = self.analyzer.analyze_file(file_path)

        self.assertEqual(result["type"], "object")
        self.assertIn("user", result["properties"])
        user_props = result["properties"]["user"]["properties"]
        self.assertIn("address", user_props)

    def test_analyze_array(self):
        """测试分析数组"""
        data = {"items": [1, 2, 3, 4, 5]}
        file_path = self.create_test_file(data)
        result = self.analyzer.analyze_file(file_path)

        self.assertEqual(result["type"], "object")
        items_analysis = result["properties"]["items"]
        self.assertEqual(items_analysis["type"], "array")
        self.assertEqual(items_analysis["length"], 5)
        self.assertIn("integer", items_analysis["item_types"])

    def test_analyze_mixed_types(self):
        """测试分析混合类型"""
        data = {
            "string_field": "hello",
            "int_field": 42,
            "float_field": 3.14,
            "bool_field": True,
            "null_field": None,
            "array_field": [1, 2, 3],
            "object_field": {"key": "value"}
        }
        file_path = self.create_test_file(data)
        result = self.analyzer.analyze_file(file_path)

        props = result["properties"]
        self.assertEqual(props["string_field"]["type"], "string")
        self.assertEqual(props["int_field"]["type"], "integer")
        self.assertEqual(props["float_field"]["type"], "number")
        self.assertEqual(props["bool_field"]["type"], "boolean")
        self.assertEqual(props["null_field"]["type"], "null")
        self.assertEqual(props["array_field"]["type"], "array")
        self.assertEqual(props["object_field"]["type"], "object")

    def test_generate_json_schema(self):
        """测试生成JSON Schema"""
        data = {
            "name": "Test",
            "count": 10,
            "active": True
        }
        file_path = self.create_test_file(data)
        analysis = self.analyzer.analyze_file(file_path)
        schema = self.analyzer.generate_json_schema(analysis, "Test Schema")

        self.assertEqual(schema["$schema"], "http://json-schema.org/draft-07/schema#")
        self.assertEqual(schema["title"], "Test Schema")
        self.assertEqual(schema["type"], "object")
        self.assertIn("properties", schema)
        self.assertIn("required", schema)

    def test_analyze_directory(self):
        """测试分析目录"""
        # 创建多个测试文件
        self.create_test_file({"a": 1}, "file1.json")
        self.create_test_file({"b": 2}, "file2.json")

        results = self.analyzer.analyze_directory(self.temp_dir, recursive=False)

        self.assertEqual(len(results), 2)
        self.assertIn("file1.json", results)
        self.assertIn("file2.json", results)

    def test_format_output(self):
        """测试格式化输出"""
        data = {"type": "object", "count": 1}

        json_output = format_output(data, "json")
        self.assertIn("\n", json_output)

        compact_output = format_output(data, "compact")
        self.assertNotIn("\n", compact_output)

    def test_empty_array(self):
        """测试空数组"""
        data = {"items": []}
        file_path = self.create_test_file(data)
        result = self.analyzer.analyze_file(file_path)

        items_analysis = result["properties"]["items"]
        self.assertEqual(items_analysis["type"], "array")
        self.assertEqual(items_analysis["length"], 0)

    def test_string_length_stats(self):
        """测试字符串长度统计"""
        data = {"short": "hi", "long": "a" * 100}
        file_path = self.create_test_file(data)
        result = self.analyzer.analyze_file(file_path)

        short_stats = result["properties"]["short"]
        self.assertEqual(short_stats["min_length"], 2)
        self.assertEqual(short_stats["max_length"], 2)

        long_stats = result["properties"]["long"]
        self.assertEqual(long_stats["min_length"], 100)

    def test_number_range_stats(self):
        """测试数值范围统计"""
        data = {"value": 42}
        file_path = self.create_test_file(data)
        result = self.analyzer.analyze_file(file_path)

        value_stats = result["properties"]["value"]
        self.assertEqual(value_stats["min"], 42)
        self.assertEqual(value_stats["max"], 42)
        self.assertEqual(value_stats["sum"], 42)


class TestCLI(unittest.TestCase):
    """测试命令行接口"""

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.temp_dir, "test.json")
        with open(self.test_file, 'w') as f:
            json.dump({"test": "data"}, f)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_file_not_found(self):
        """测试文件不存在的情况"""
        import sys
        from io import StringIO

        # 保存原始stdout和stderr
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = StringIO()
        sys.stderr = StringIO()

        try:
            # 模拟命令行参数
            import argparse
            with self.assertRaises(SystemExit):
                parser = argparse.ArgumentParser()
                parser.add_argument("path")
                parser.parse_args(["/nonexistent/path"])
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr


if __name__ == "__main__":
    unittest.main()
