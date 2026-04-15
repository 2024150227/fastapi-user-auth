# 用户认证系统（FastAPI + MySQL）

## 项目介绍
基于 FastAPI 开发的用户登录注册系统，使用 SQLAlchemy 连接数据库，实现 JWT 登录验证、密码加密等功能。

## 技术栈
- Python 3.10+
- FastAPI
- SQLAlchemy（异步）
- MySQL
- JWT 身份验证

## 功能
- 用户注册
- 用户登录
- Token 验证
- 密码加密存储

## 运行方式
1. 安装依赖：pip install -r requirements.txt
2. 配置数据库信息
3. 启动：uvicorn main:app --reload