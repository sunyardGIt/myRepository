# -*- coding: utf-8 -*-
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from datetime import datetime
import os

# 设置工作目录
os.chdir(r'e:\APP\github\myRepository\需求设计')

# 创建工作簿
wb = Workbook()
ws = wb.active
ws.title = '项目阶段分析'

# 定义样式
header_font = Font(bold=True, size=12, color='FFFFFF')
header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
header_alignment = Alignment(horizontal='center', vertical='center')

phase_font = Font(bold=True, size=11)
phase_fill = PatternFill(start_color='D9E1F2', end_color='D9E1F2', fill_type='solid')
phase_alignment = Alignment(horizontal='left', vertical='center')

task_alignment = Alignment(horizontal='left', vertical='center', wrap_text=True)
number_alignment = Alignment(horizontal='center', vertical='center')

total_font = Font(bold=True, size=11)
total_fill = PatternFill(start_color='FFC000', end_color='FFC000', fill_type='solid')

thin_border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# 设置列宽
ws.column_dimensions['A'].width = 18
ws.column_dimensions['B'].width = 35
ws.column_dimensions['C'].width = 15
ws.column_dimensions['D'].width = 15
ws.column_dimensions['E'].width = 15

# 写入标题
ws.merge_cells('A1:E1')
ws['A1'] = '邢台银行事后监督系统报表功能 - 项目阶段分析'
ws['A1'].font = header_font
ws['A1'].fill = header_fill
ws['A1'].alignment = header_alignment
ws['A1'].border = thin_border

# 表头
headers = ['项目阶段', '工作内容', '具体任务', '工作量（天）', '折合人月']
for col, header in enumerate(headers, 1):
    cell = ws.cell(row=2, column=col, value=header)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_alignment
    cell.border = thin_border

# 数据定义 - 项目阶段数据
project_data = [
    # 需求阶段
    ('需求阶段', '需求调研与分析', '需求调研', 2, 0.10),
    ('', '', '需求分析', 2, 0.10),
    ('', '需求文档编写', '需求规格说明书', 3, 0.14),
    ('', '需求评审与确认', '需求评审会议', 2, 0.10),
    ('', '界面原型设计', '原型设计', 2, 0.10),
    ('需求阶段小计', '', '', 11, 0.52),
    
    # 开发阶段
    ('开发阶段', '数据库设计与开发', '数据库设计', 3, 0.14),
    ('', '后端接口开发', '接口开发', 8, 0.38),
    ('', '前端页面开发', '页面开发', 10, 0.48),
    ('', '数据对接与集成', '数据对接', 4, 0.19),
    ('', '功能联调测试', '联调测试', 3, 0.14),
    ('开发阶段小计', '', '', 28, 1.33),
    
    # SIT测试阶段
    ('SIT测试阶段', '测试计划制定', '测试计划', 1, 0.05),
    ('', '系统集成测试', '集成测试', 3, 0.14),
    ('', '功能测试', '功能测试', 4, 0.19),
    ('', '性能测试', '性能测试', 2, 0.10),
    ('', '兼容性测试', '兼容性测试', 2, 0.10),
    ('', 'Bug修复', 'Bug修复', 4, 0.19),
    ('SIT测试阶段小计', '', '', 16, 0.76),
    
    # UAT测试阶段
    ('UAT测试阶段', 'UAT准备', '环境部署', 1, 0.05),
    ('', '用户验收测试', 'UAT测试', 5, 0.24),
    ('', '问题修复', '问题修复', 3, 0.14),
    ('', '用户培训', '用户培训', 2, 0.10),
    ('', '文档完善', '文档完善', 2, 0.10),
    ('UAT测试阶段小计', '', '', 13, 0.62),
    
    # 上线阶段
    ('上线阶段', '上线准备', '部署准备', 2, 0.10),
    ('', '生产环境部署', '环境部署', 1, 0.05),
    ('', '上线验证', '上线验证', 2, 0.10),
    ('', '上线支持', '上线支持', 3, 0.14),
    ('', '项目验收', '项目验收', 1, 0.05),
    ('上线阶段小计', '', '', 9, 0.43),
    
    # 总计
    ('项目总计', '', '', 77, 3.66),
]

# 写入数据
row = 3
for data in project_data:
    phase, work, task, days, person_month = data
    
    # 判断是否为阶段小计或总计
    is_total = '小计' in phase or '总计' in phase
    
    # 写入各列
    cell_a = ws.cell(row=row, column=1, value=phase if phase else '')
    cell_b = ws.cell(row=row, column=2, value=work)
    cell_c = ws.cell(row=row, column=3, value=task)
    cell_d = ws.cell(row=row, column=4, value=days)
    cell_e = ws.cell(row=row, column=5, value=person_month)
    
    # 应用样式
    if is_total:
        # 小计行样式
        for cell in [cell_a, cell_b, cell_c, cell_d, cell_e]:
            cell.font = total_font
            cell.fill = total_fill
            cell.alignment = number_alignment if cell.column > 3 else phase_alignment
            cell.border = thin_border
        # 合并B和C列
        ws.merge_cells(f'B{row}:C{row}')
    elif phase and not is_total:
        # 阶段行样式
        for cell in [cell_a, cell_b, cell_c, cell_d, cell_e]:
            cell.font = phase_font
            cell.fill = phase_fill
            cell.alignment = phase_alignment if cell.column <= 3 else number_alignment
            cell.border = thin_border
    else:
        # 普通任务行样式
        for cell in [cell_a, cell_b, cell_c]:
            cell.fill = phase_fill
            cell.alignment = phase_alignment
            cell.border = thin_border
        for cell in [cell_d, cell_e]:
            cell.alignment = number_alignment
            cell.border = thin_border
    
    row += 1

# 添加说明
row += 1
ws.cell(row=row, column=1, value='说明：').font = Font(bold=True, size=11)
row += 1
notes = [
    '1. 项目总工期：11周（77天）',
    '2. 投入人员：1人（全职）',
    '3. 结算方式：人月结算',
    '4. 人月单价：20,000元/人月',
    '5. 项目总价：73,200元（标准报价）',
    '6. 含风险预留总价：84,180元（推荐）'
]
for note in notes:
    ws.cell(row=row, column=1, value=note)
    row += 1

# 保存文件
filename = '邢台银行报表项目阶段分析.xlsx'
wb.save(filename)

print(f"Excel文件已生成：{filename}")
print(f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"文件路径：{os.path.abspath(filename)}")