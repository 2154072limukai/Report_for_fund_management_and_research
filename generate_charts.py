import pandas as pd
import plotly.express as px
from plotly.offline import plot
import numpy as np

# --- 1. 基金和研究数据 (请替换为您实际的100万模拟交易数据) ---
# 假设我们有 100 个交易日的数据
DAYS = 100
dates = pd.date_range(start='2024-01-01', periods=DAYS)

# 模拟：基金净值 (从100万开始，略有增长)
# 使用 np.cumsum 模拟净值曲线
fund_returns = np.cumsum(np.random.normal(0.001, 0.015, DAYS)) * 1000000
fund_value = fund_returns + 1000000  # 最终净值
fund_df = pd.DataFrame({'Date': dates, '净值 (CNY)': fund_value})

# 模拟：研究数据 (比特币 vs 黄金)
btc_prices = np.cumsum(np.random.normal(10, 50, DAYS)) + 30000
gold_prices = np.cumsum(np.random.normal(0.5, 1, DAYS)) + 2000
research_df = pd.DataFrame({
    'Date': dates,
    'Bitcoin Price': btc_prices,
    'Gold Price': gold_prices
})

# --- 2. 生成 Plotly 图表配置 ---

# 配置：让图表更适合嵌入 (隐藏 Plotly 标志)
config = {'displayModeBar': True, 'scrollZoom': True}

# --- 3. 生成基金表现图 (fund_performance.html) ---
fig_fund = px.line(fund_df, x='Date', y='净值 (CNY)',
                   title='📈 模拟基金净值表现 (100万模拟资金)',
                   template="plotly_white")
fig_fund.update_layout(title_x=0.5)

# 导出为独立 HTML 文件
plot(fig_fund, filename='fund_performance.html', auto_open=False,
     include_plotlyjs='cdn', config=config)

# --- 4. 生成研究分析图 (research_analysis.html) ---
fig_research = px.line(research_df, x='Date', y=['Bitcoin Price', 'Gold Price'],
                       title='🔬 Bitcoin vs Gold 历史走势对比',
                       template="plotly_dark") # 换个模板突出研究主题
fig_research.update_layout(title_x=0.5)

# 导出为独立 HTML 文件
plot(fig_research, filename='research_analysis.html', auto_open=False,
     include_plotlyjs='cdn', config=config)

print("✅ 两个图表文件已成功生成：fund_performance.html 和 research_analysis.html")