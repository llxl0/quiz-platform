# 智能刷题平台

一个支持自定义题库导入的刷题网站，用户可以导入文档题库进行个性化学习，适用于考公考编、考研、找工作笔试和学习职业知识的刷题学习。

## 功能特点

### 🎯 核心功能
- **自定义题库导入**：支持多种文档格式（PDF、Word、TXT、Markdown）
- **智能题目解析**：自动识别题目、选项和答案，支持手动调整
- **多种题型支持**：单选、多选、判断、填空、简答题
- **个性化刷题**：根据用户需求定制练习内容
- **学习记录追踪**：记录答题历史和错题回顾

### 🎨 用户体验
- **简洁界面设计**：专业、清晰的用户界面
- **响应式布局**：支持桌面和移动设备
- **实时反馈**：即时显示答题结果和解析

### 🎓 适用场景
- 公务员考试备考
- 研究生入学考试
- 求职笔试准备
- 职业技能学习
- 各类资格考试

## 技术架构

### 前端技术栈
- **React 18**：现代化前端框架
- **Vite**：快速构建工具
- **Tailwind CSS**：实用优先的CSS框架
- **shadcn/ui**：高质量UI组件库
- **Lucide React**：美观的图标库

### 后端技术栈
- **Flask**：轻量级Python Web框架
- **SQLAlchemy**：Python SQL工具包和ORM
- **SQLite**：轻量级数据库
- **Flask-CORS**：跨域资源共享支持

### 文档解析
- **PyPDF2**：PDF文档解析
- **python-docx**：Word文档解析
- **智能文本解析**：自动识别题目结构

## 项目结构

```
quiz-platform/                 # 前端项目
├── src/
│   ├── components/            # React组件
│   ├── utils/                # 工具函数
│   ├── App.jsx               # 主应用组件
│   └── main.jsx              # 应用入口
├── public/                   # 静态资源
└── package.json              # 依赖配置

quiz-backend/                  # 后端项目
├── src/
│   ├── models/               # 数据模型
│   ├── routes/               # API路由
│   ├── utils/                # 工具函数
│   └── main.py               # 应用入口
├── requirements.txt          # Python依赖
└── README.md                 # 后端说明

sample_questions.txt          # 示例题目文件
```

## 快速开始

### 环境要求
- Node.js 18+
- Python 3.8+
- npm 或 pnpm

### 安装和运行

#### 1. 克隆项目
```bash
git clone <repository-url>
cd quiz-platform-project
```

#### 2. 启动后端服务
```bash
cd quiz-backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
```

后端服务将在 http://localhost:5000 启动

#### 3. 启动前端服务
```bash
cd quiz-platform
npm install  # 或 pnpm install
npm run dev  # 或 pnpm run dev
```

前端服务将在 http://localhost:5174 启动

### 使用说明

#### 1. 用户注册/登录
- 访问网站首页
- 选择注册或登录
- 输入用户名和密码

#### 2. 创建题库
- 登录后点击"创建题库"
- 输入题库名称和描述
- 确认创建

#### 3. 导入题目
- 进入题库详情页面
- 点击"导入文档"
- 选择支持的文档格式文件
- 预览解析结果并确认保存

#### 4. 开始刷题
- 在题库页面点击"开始刷题"
- 按照题目类型进行答题
- 查看答题结果和解析

## 支持的文档格式

| 格式 | 扩展名 | 说明 |
|------|--------|------|
| 纯文本 | .txt | 支持UTF-8和GBK编码 |
| Markdown | .md | 支持标准Markdown格式 |
| PDF文档 | .pdf | 自动提取文本内容 |
| Word文档 | .docx, .doc | 支持新旧版本Word格式 |

## 题目格式示例

```
1. 中华人民共和国成立于哪一年？
A. 1948年
B. 1949年
C. 1950年
D. 1951年
答案：B
解析：中华人民共和国成立于1949年10月1日。

2. 判断题：地球是太阳系中最大的行星。
A. 正确
B. 错误
答案：B
解析：木星是太阳系中最大的行星。
```

## 开发计划

### 已完成功能 ✅
- [x] 用户认证系统
- [x] 题库管理功能
- [x] 多格式文档解析
- [x] 智能题目识别
- [x] 刷题功能实现
- [x] 响应式界面设计

### 计划中功能 🚧
- [ ] 学习统计分析
- [ ] 错题本功能
- [ ] 题目收藏功能
- [ ] 学习计划制定
- [ ] 社区分享功能
- [ ] 移动端APP

## 贡献指南

欢迎提交Issue和Pull Request来帮助改进项目！

### 开发环境设置
1. Fork项目到你的GitHub账户
2. 克隆你的Fork到本地
3. 创建新的功能分支
4. 进行开发和测试
5. 提交Pull Request

### 代码规范
- 前端：遵循React和JavaScript最佳实践
- 后端：遵循PEP 8 Python代码规范
- 提交信息：使用清晰的提交信息描述变更

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交 GitHub Issue
- 发送邮件至项目维护者

---

**智能刷题平台** - 让学习更高效，让备考更轻松！

