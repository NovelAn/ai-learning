#!/usr/bin/env python3
"""
员工薪资分析和可视化报告生成器
功能：
1. 读取员工CSV数据
2. 计算各部门平均工资和统计信息
3. 生成柱形图可视化（PNG格式）
4. 创建Markdown格式的分析报告
"""

import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def main():
    """主函数：执行完整的分析流程"""
    print("="*60)
    print("🚀 员工薪资分析系统启动")
    print("="*60)

    # 1. 读取数据
    print("\n📁 加载员工数据...")
    try:
        df = pd.read_csv('employees.csv', names=['姓名', '部门', '工资'], encoding='utf-8')
        print(f"✅ 成功加载 {len(df)} 条员工数据")
        print("\n前5条数据预览：")
        print(df.head())
    except FileNotFoundError:
        print("❌ 错误：未找到 'employees.csv' 文件")
        print("请确保文件存在于当前目录")
        return
    except Exception as e:
        print(f"❌ 数据加载失败：{e}")
        return

    # 2. 分析各部门薪资
    print("\n📊 分析各部门薪资情况...")
    dept_analysis = df.groupby('部门')['工资'].agg(['mean', 'count', 'sum']).round(2)
    dept_analysis.columns = ['平均工资', '员工数量', '部门总工资']
    dept_analysis = dept_analysis.sort_values('平均工资', ascending=False)
    print("\n部门薪资统计表：")
    print(dept_analysis)

    # 3. 生成柱形图
    print("\n📈 生成薪资可视化图表...")
    plt.style.use('default')
    # 设置中文字体以解决乱码问题
    plt.rcParams['font.sans-serif'] = ['Arial Unicode MS'] 
    plt.rcParams['axes.unicode_minus'] = False

    # 创建子图
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))

    # 部门平均工资对比
    bars1 = ax1.bar(dept_analysis.index, dept_analysis['平均工资'], color='skyblue')
    ax1.set_title('各部门平均工资对比', fontsize=14, fontweight='bold')
    ax1.set_ylabel('平均工资 (元)')
    ax1.grid(axis='y', alpha=0.3)

    # 添加数值标签
    for i, (bar, val) in enumerate(zip(bars1, dept_analysis['平均工资'])):
        ax1.text(i, val + 100, f'{val:,.0f}', ha='center', va='bottom', fontweight='bold')

    # 各部门员工数量
    bars2 = ax2.bar(dept_analysis.index, dept_analysis['员工数量'], color='lightgreen')
    ax2.set_title('各部门员工数量', fontsize=14, fontweight='bold')
    ax2.set_ylabel('员工数量 (人)')
    ax2.grid(axis='y', alpha=0.3)

    # 添加数值标签
    for i, (bar, val) in enumerate(zip(bars2, dept_analysis['员工数量'])):
        ax2.text(i, val + 0.1, f'{int(val)}', ha='center', va='bottom', fontweight='bold')

    # 工资分布直方图
    ax3.hist(df['工资'], bins=8, color='orange', alpha=0.7, edgecolor='black')
    ax3.set_title('工资分布直方图', fontsize=14, fontweight='bold')
    ax3.set_xlabel('工资 (元)')
    ax3.set_ylabel('人数')
    ax3.grid(axis='y', alpha=0.3)

    # 水平条形图 - 总工资分布
    bars4 = ax4.barh(dept_analysis.index, dept_analysis['部门总工资'], color='coral')
    ax4.set_title('各部门工资总额对比', fontsize=14, fontweight='bold')
    ax4.set_xlabel('工资总额 (元)')
    ax4.grid(axis='x', alpha=0.3)

    # 添加数值标签
    for i, (bar, val) in enumerate(zip(bars4, dept_analysis['部门总工资'])):
        ax4.text(val + 1000, i, f'{val:,.0f}', ha='left', va='center', fontweight='bold')

    plt.tight_layout()
    plt.savefig('salary_charts.png', dpi=300, bbox_inches='tight')
    print("✅ 图表已保存为 'salary_charts.png'")

    # 4. 生成Markdown报告
    print("\n📝 生成分析报告...")
    report_content = generate_markdown_report(df, dept_analysis)

    # 保存报告
    with open('report.md', 'w', encoding='utf-8') as f:
        f.write(report_content)
    print("✅ 分析报告已保存为 'report.md'")

    print("\n" + "="*60)
    print("🎉 分析完成！生成文件：")
    print("  📊 工资图表：salary_charts.png")
    print("  📋 分析报告：report.md")
    print("="*60)

def generate_markdown_report(df, dept_analysis):
    """生成Markdown格式的分析报告"""
    # 总体统计
    total_employees = len(df)
    total_salary = df['工资'].sum()
    avg_salary = df['工资'].mean()
    max_salary = df['工资'].max()
    min_salary = df['工资'].min()

    # 报告时间
    now = datetime.now().strftime("%Y年%m月%d日 %H:%M")

    # 关键发现
    highest_dept = dept_analysis.index[0]
    lowest_dept = dept_analysis.index[-1]
    highest_salary = dept_analysis.iloc[0]['平均工资']
    lowest_salary = dept_analysis.iloc[-1]['平均工资']

    report = f"""# 员工薪资分析报告

**报告生成时间：{now}**

## 📊 总体概览

- 员工总数：{total_employees} 人
- 工资总额：¥{total_salary:,}
- 平均工资：¥{avg_salary:,.2f}
- 最高工资：¥{max_salary:,}
- 最低工资：¥{min_salary:,}

## 💼 各部门薪资详情

### 部门工资排名（按平均工资）

"""

    # 添加部门详细信息
    for i, (dept, row) in enumerate(dept_analysis.iterrows(), 1):
        report += f"""{i}. **{dept}**
   - 平均工资：¥{row['平均工资']:,.2f}
   - 员工人数：{int(row['员工数量'])} 人
   - 部门工资总和：¥{row['部门总工资']:,.2f}
   - 占比：{(row['员工数量']/total_employees)*100:.1f}%

"""

    report += f"""
## 📈 关键发现

### 🏆 薪资表现
- **最高薪部门**：**{highest_dept}**（¥{highest_salary:,.2f}）
- **最低薪部门**：**{lowest_dept}**（¥{lowest_salary:,.2f}）
- **部门薪资差距**：¥{highest_salary - lowest_salary:,.2f}

### 📊 数据可视化

![薪资分析报告图表](salary_charts.png)

*图表说明：*
- *左上：各部门平均工资对比*
- *右上：各部门员工数量*
- *左下：整体工资分布直方图*
- *右下：各部门工资总额对比*

## 💡 建议与洞察

### 1. 薪资结构建议
- **{highest_dept}** 部门薪资水平较高，建议评估其产出价值比
- **{lowest_dept}** 部门可能需要考虑薪资调整以提高员工满意度

### 2. 人力成本分析
- 各部门员工分布相对合理
- 平均工资处于合理范围内

### 3. 后续行动
- 定期跟踪薪资变化趋势
- 结合员工绩效进行薪资调整
- 考虑市场薪资水平对标

---

**💾 数据文件**：employees.csv
**📈 图表文件**：salary_charts.png
**📋 生成时间**：{now}
"""
    return report

if __name__ == "__main__":
    main()