#!/usr/bin/env python3
"""
生成测试用例 Excel 文件
表头背景色为橙色 (RGB: 255, 165, 0)
"""

from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter


def generate_test_cases(output_path, test_cases=None):
    """
    生成测试用例 Excel 文件

    Args:
        output_path: 输出文件路径
        test_cases: 测试用例数据列表，每个元素是一个字典
                   如果为 None，则创建一个空模板
    """
    wb = Workbook()
    ws = wb.active
    ws.title = "测试用例"

    # 定义橙色填充
    orange_fill = PatternFill(start_color="FFA500", end_color="FFA500", fill_type="solid")

    # 定义表头字体
    header_font = Font(bold=True, color="FFFFFF")

    # 定义表头对齐方式
    header_alignment = Alignment(horizontal="center", vertical="center")

    # 表头
    headers = [
        "用例编号",
        "一级功能",
        "二级功能",
        "三级功能",
        "用例标题",
        "前置条件",
        "操作步骤",
        "预期结果",
        "实际结果"
    ]

    # 写入表头
    for col_idx, header in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.fill = orange_fill
        cell.font = header_font
        cell.alignment = header_alignment

    # 设置列宽
    column_widths = [15, 15, 15, 15, 30, 20, 30, 30, 30]
    for idx, width in enumerate(column_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width

    # 如果有测试用例数据，写入数据
    if test_cases:
        for row_idx, case in enumerate(test_cases, start=2):
            ws.cell(row=row_idx, column=1, value=case.get("用例编号", ""))
            ws.cell(row=row_idx, column=2, value=case.get("一级功能", ""))
            ws.cell(row=row_idx, column=3, value=case.get("二级功能", ""))
            ws.cell(row=row_idx, column=4, value=case.get("三级功能", ""))
            ws.cell(row=row_idx, column=5, value=case.get("用例标题", ""))
            ws.cell(row=row_idx, column=6, value=case.get("前置条件", ""))
            ws.cell(row=row_idx, column=7, value=case.get("操作步骤", ""))
            ws.cell(row=row_idx, column=8, value=case.get("预期结果", ""))
            ws.cell(row=row_idx, column=9, value=case.get("实际结果", ""))

    # 保存文件
    wb.save(output_path)
    print(f"✓ 测试用例文件已生成: {output_path}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("用法: python generate_test_cases.py <output.xlsx> [--data 'json_data']")
        sys.exit(1)

    output_path = sys.argv[1]
    generate_test_cases(output_path)
