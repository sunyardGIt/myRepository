# -*- coding: utf-8 -*-
import xlsxwriter
from datetime import datetime
import os

# 设置工作目录
os.chdir(r'e:\APP\github\myRepository\需求设计')

# 创建工作簿
workbook = xlsxwriter.Workbook('邢台银行报表项目阶段分析.xlsx')
worksheet = workbook.add_worksheet('项目阶段分析')

# 定义格式
header_format = workbook.add_format({
    'bold': True,
    'font_size': 12,
    'bg_color': '#4472C4',
    'font_color': 'white',
    'border': 1,
    'align': 'center',
    'valign': 'vcenter'
})

phase_format = workbook.add_format({
    'bold': True,
    'font_size': 11,
    'bg_color': '#D9E1F2',
    'border': 1,
    'align': 'left',
    'valign': 'vcenter'
})

task_format = workbook.add_format({
    'font_size': 10,
    'border': 1,
    'align': 'left',
    'valign': 'vcenter',
    'text_wrap': True
})

number_format = workbook.add_format({
    'font_size': 10,
    'border': 1,
    'align': 'center',
    'valign': 'vcenter'
})

total_format = workbook.add_format({
    'bold': True,
    'font_size': 11,
    'bg_color': '#FFC000',
    'border': 1,
    'align': 'center',
    'valign': 'vcenter'
})

# 设置列宽
worksheet.set_column('A:A', 18)  # 阶段
worksheet.set_column('B:B', 35)  # 工作内容
worksheet.set_column('C:C', 15)  # 具体任务
worksheet.set_column('D:D', 15)  # 工作量（天）
worksheet.set_column('E:E', 15)  # 折合人月

# 写入标题
worksheet.merge_range('A1:E1', '邢台银行事后监督系统报表功能 - 项目阶段分析', header_format)
worksheet.write('A2', '项目阶段', header_format)
worksheet.write('B2', '工作内容', header_format)
worksheet.write('C2', '具体任务', header_format)
worksheet.write('D2', '工作量（天）', header_format)
worksheet.write('E2', '折合人月', header_format)

# 数据定义
row = 2

# 1. 需求阶段
worksheet.write(row, 0, '需求阶段', phase_format)
worksheet.write(row, 1, '需求调研与分析', task_format)
worksheet.write(row, 2, '需求调研', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '', task_format)
worksheet.write(row, 2, '需求分析', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '需求文档编写', task_format)
worksheet.write(row, 2, '需求规格说明书', task_format)
worksheet.write(row, 3, 3, number_format)
worksheet.write(row, 4, 0.14, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '需求评审与确认', task_format)
worksheet.write(row, 2, '需求评审会议', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '界面原型设计', task_format)
worksheet.write(row, 2, '原型设计', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

# 需求阶段小计
worksheet.write(row, 0, '需求阶段小计', total_format)
worksheet.merge_range(f'B{row+1}:C{row+1}', '', total_format)
worksheet.write(row, 3, 11, total_format)
worksheet.write(row, 4, 0.52, total_format)
row += 1

# 2. 开发阶段
worksheet.write(row, 0, '开发阶段', phase_format)
worksheet.write(row, 1, '数据库设计与开发', task_format)
worksheet.write(row, 2, '数据库设计', task_format)
worksheet.write(row, 3, 3, number_format)
worksheet.write(row, 4, 0.14, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '后端接口开发', task_format)
worksheet.write(row, 2, '接口开发', task_format)
worksheet.write(row, 3, 8, number_format)
worksheet.write(row, 4, 0.38, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '前端页面开发', task_format)
worksheet.write(row, 2, '页面开发', task_format)
worksheet.write(row, 3, 10, number_format)
worksheet.write(row, 4, 0.48, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '数据对接与集成', task_format)
worksheet.write(row, 2, '数据对接', task_format)
worksheet.write(row, 3, 4, number_format)
worksheet.write(row, 4, 0.19, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '功能联调测试', task_format)
worksheet.write(row, 2, '联调测试', task_format)
worksheet.write(row, 3, 3, number_format)
worksheet.write(row, 4, 0.14, number_format)
row += 1

# 开发阶段小计
worksheet.write(row, 0, '开发阶段小计', total_format)
worksheet.merge_range(f'B{row+1}:C{row+1}', '', total_format)
worksheet.write(row, 3, 28, total_format)
worksheet.write(row, 4, 1.33, total_format)
row += 1

# 3. SIT测试阶段
worksheet.write(row, 0, 'SIT测试阶段', phase_format)
worksheet.write(row, 1, '测试计划制定', task_format)
worksheet.write(row, 2, '测试计划', task_format)
worksheet.write(row, 3, 1, number_format)
worksheet.write(row, 4, 0.05, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '系统集成测试', task_format)
worksheet.write(row, 2, '集成测试', task_format)
worksheet.write(row, 3, 3, number_format)
worksheet.write(row, 4, 0.14, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '功能测试', task_format)
worksheet.write(row, 2, '功能测试', task_format)
worksheet.write(row, 3, 4, number_format)
worksheet.write(row, 4, 0.19, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '性能测试', task_format)
worksheet.write(row, 2, '性能测试', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '兼容性测试', task_format)
worksheet.write(row, 2, '兼容性测试', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, 'Bug修复', task_format)
worksheet.write(row, 2, 'Bug修复', task_format)
worksheet.write(row, 3, 4, number_format)
worksheet.write(row, 4, 0.19, number_format)
row += 1

# SIT测试阶段小计
worksheet.write(row, 0, 'SIT测试阶段小计', total_format)
worksheet.merge_range(f'B{row+1}:C{row+1}', '', total_format)
worksheet.write(row, 3, 16, total_format)
worksheet.write(row, 4, 0.76, total_format)
row += 1

# 4. UAT测试阶段
worksheet.write(row, 0, 'UAT测试阶段', phase_format)
worksheet.write(row, 1, 'UAT准备', task_format)
worksheet.write(row, 2, '环境部署', task_format)
worksheet.write(row, 3, 1, number_format)
worksheet.write(row, 4, 0.05, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '用户验收测试', task_format)
worksheet.write(row, 2, 'UAT测试', task_format)
worksheet.write(row, 3, 5, number_format)
worksheet.write(row, 4, 0.24, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '问题修复', task_format)
worksheet.write(row, 2, '问题修复', task_format)
worksheet.write(row, 3, 3, number_format)
worksheet.write(row, 4, 0.14, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '用户培训', task_format)
worksheet.write(row, 2, '用户培训', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '文档完善', task_format)
worksheet.write(row, 2, '文档完善', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

# UAT测试阶段小计
worksheet.write(row, 0, 'UAT测试阶段小计', total_format)
worksheet.merge_range(f'B{row+1}:C{row+1}', '', total_format)
worksheet.write(row, 3, 13, total_format)
worksheet.write(row, 4, 0.62, total_format)
row += 1

# 5. 上线阶段
worksheet.write(row, 0, '上线阶段', phase_format)
worksheet.write(row, 1, '上线准备', task_format)
worksheet.write(row, 2, '部署准备', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '生产环境部署', task_format)
worksheet.write(row, 2, '环境部署', task_format)
worksheet.write(row, 3, 1, number_format)
worksheet.write(row, 4, 0.05, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '上线验证', task_format)
worksheet.write(row, 2, '上线验证', task_format)
worksheet.write(row, 3, 2, number_format)
worksheet.write(row, 4, 0.10, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '上线支持', task_format)
worksheet.write(row, 2, '上线支持', task_format)
worksheet.write(row, 3, 3, number_format)
worksheet.write(row, 4, 0.14, number_format)
row += 1

worksheet.write(row, 0, '', phase_format)
worksheet.write(row, 1, '项目验收', task_format)
worksheet.write(row, 2, '项目验收', task_format)
worksheet.write(row, 3, 1, number_format)
worksheet.write(row, 4, 0.05, number_format)
row += 1

# 上线阶段小计
worksheet.write(row, 0, '上线阶段小计', total_format)
worksheet.merge_range(f'B{row+1}:C{row+1}', '', total_format)
worksheet.write(row, 3, 9, total_format)
worksheet.write(row, 4, 0.43, total_format)
row += 1

# 总计
worksheet.write(row, 0, '项目总计', total_format)
worksheet.merge_range(f'B{row+1}:C{row+1}', '', total_format)
worksheet.write(row, 3, 77, total_format)
worksheet.write(row, 4, 3.66, total_format)

# 添加说明
row += 2
note_format = workbook.add_format({'bold': True, 'font_size': 11})
worksheet.write(row, 0, '说明：', note_format)
row += 1
worksheet.write(row, 0, '1. 项目总工期：11周（77天）')
row += 1
worksheet.write(row, 0, '2. 投入人员：1人（全职）')
row += 1
worksheet.write(row, 0, '3. 结算方式：人月结算')
row += 1
worksheet.write(row, 0, '4. 人月单价：20,000元/人月')
row += 1
worksheet.write(row, 0, '5. 项目总价：73,200元（标准报价）')
row += 1
worksheet.write(row, 0, '6. 含风险预留总价：84,180元（推荐）')

# 关闭工作簿
workbook.close()

print("Excel文件已生成：邢台银行报表项目阶段分析.xlsx")
print("生成时间：{}".format(datetime.now().strftime('%Y-%m-%d %H:%M:%S')))