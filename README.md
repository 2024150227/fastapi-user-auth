头条后端系统 (toutiao_backend)

 📖 项目介绍
基于 FastAPI 框架开发的头条类内容平台后端服务，采用异步架构设计，实现了用户管理、内容发布、权限控制等核心功能，为前端提供完整的 RESTful API 接口。

 🛠️ 技术栈
- **后端框架**：FastAPI (Python 3.11+)
- **ORM 框架**：SQLAlchemy (异步)
- **数据库**：MySQL
- **认证授权**：JWT Token 认证、密码哈希加密
- **其他工具**：Pydantic 数据校验、自定义异常处理、ORM 转 JSON 工具

 📁 项目结构
toutiao_backend/
├── config/         # 项目配置文件
├── crud/           # 数据库增删改查操作
├── models/         # SQLAlchemy ORM 模型定义
├── routers/        # API 路由接口
├── schemas/        # Pydantic 数据模型
├── utils/          # 工具函数（异常处理、安全工具、响应封装等）
├── main.py         # 项目入口文件
├── requirements.txt # 项目依赖清单
└── README.md       # 项目说明文档

 ✨ 核心功能
- 🔐 **用户认证**：用户注册/登录、JWT 身份校验、权限控制
- 📝 **内容管理**：文章/头条内容的发布、编辑、删除、查询
- 📊 **数据交互**：完整的 CRUD 接口，支持异步数据库操作
- 🛡️ **异常处理**：全局自定义异常捕获，统一返回格式
- 🔄 **工具封装**：ORM 模型转 JSON、安全工具等通用工具函数

 🚀 快速启动

1. 环境要求
- Python 3.10+
- MySQL 8.0+

 2. 安装依赖
```bash
pip install -r requirements.txt
3、配置数据库
修改  config/  目录下的数据库配置文件，填入你的 MySQL 连接信息。
 
4. 启动服务
uvicorn main:app --reload
5、访问接口文档
启动后访问： http://127.0.0.1:8000/docs  查看完整的 API 接口文档
📌 项目亮点
采用异步架构，提升接口响应性能
遵循分层设计（路由/模型/CRUD/工具），代码结构清晰，可维护性强
完善的异常处理和日志系统，便于问题排查
标准化的 RESTful API 设计，符合行业开发规范
🧑‍💻 作者
[高铨] - 深圳大学软件工程专业
- GitHub: https://github.com/2024150227
