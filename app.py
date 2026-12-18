import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="数据可视化小工具", page_icon="📊", layout="wide")

st.title("📊 数据可视化小工具")
st.markdown("一个用 **Streamlit** 构建的简单 Web 应用示例。")

# 侧边栏参数
with st.sidebar:
    st.header("⚙️ 参数设置")
    n = st.slider("数据点数量", 10, 200, 50, 10)
    chart_type = st.selectbox("图表类型", ["折线图", "柱状图", "面积图"])
    add_noise = st.checkbox("添加随机噪声", value=True)

# 生成数据
np.random.seed(42)
x = np.arange(n)
y = 100 + 20 * np.sin(x / 10)
if add_noise:
    y += np.random.normal(0, 5, n)

df = pd.DataFrame({"序号": x, "数值": y.round(2)})

# 指标
col1, col2, col3 = st.columns(3)
col1.metric("数据点数量", len(df))
col2.metric("平均值", f"{df['数值'].mean():.2f}")
col3.metric("最大值", f"{df['数值'].max():.2f}")

# 图表
if chart_type == "折线图":
    st.line_chart(df.set_index("序号"))
elif chart_type == "柱状图":
    st.bar_chart(df.set_index("序号"))
else:
    st.area_chart(df.set_index("序号"))

# 数据表
with st.expander("查看原始数据"):
    st.dataframe(df, use_container_width=True)
