# 数据可视化小工具

一个用 Streamlit 构建的简单 Web 应用，用于作业演示。

## 本地运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 部署到 Streamlit Community Cloud

1. 将本仓库推送到 GitHub。
2. 打开 https://share.streamlit.io 并用 GitHub 登录。
3. 点击 "New app"，选择仓库、分支和入口文件 `app.py`。
4. 点击 Deploy，等待部署完成，即可获得 `https://<app>.streamlit.app` 的域名。
