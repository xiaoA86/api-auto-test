# Python 接口自动化测试项目

## 项目简介
使用 Python + pytest + requests 搭建的接口自动化测试小项目，测试公开接口 jsonplaceholder。

## 目录说明
- `test_api.py`：接口测试用例
- `conftest.py`：公共 fixture（请求会话、配置读取）
- `config.yaml`：测试环境配置
- `logger.py`：日志工具
- `report.html`：测试报告（运行后生成）

## 如何运行
```bash
pip install pytest requests pyyaml pytest-html
pytest -v