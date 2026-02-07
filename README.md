# AI Risk Assessment System (企业智能风控评估系统)

基于 **DeepSeek V3** 大模型的智能保险尽调与风控评估平台，支持五维度风险量化、TRL技术成熟度分析和AI专家会审。

## ✨ 核心功能

- **🔍 全网深度检索**: 自动化企业信息抓取与整合
- **📊 五维风控模型**: 量化评估科学、技术、经济、社会、转化五大维度
- **🎯 TRL分析**: 基于技术就绪度1-9级标准的成熟度评估
- **👥 AI专家会审**: 模拟多领域专家背靠背打分与点评
- **💬 智能问答助手**: 支持上下文感知的报告解读与咨询
- **🎨 现代化界面**: 采用玻璃拟态设计，支持卡片式报告展示

## 🛠️ 技术栈

| 类别 | 技术 |
|------|------|
| **后端** | Python 3.9+, Flask, OpenAI SDK |
| **前端** | HTML5, TailwindCSS, Alpine.js, Chart.js |
| **AI模型** | DeepSeek-V3 / DeepSeek-R1 |

## 🚀 本地部署指南

### 前置要求

- Python 3.9 或更高版本
- Git
- DeepSeek API Key ([获取地址](https://platform.deepseek.com))

### 安装步骤

#### 1. 克隆仓库

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/risk-assessment.git
cd risk-assessment
```

#### 2. 创建虚拟环境

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

#### 3. 安装依赖

```bash
pip install -r requirements.txt
```

#### 4. 配置环境变量

复制示例配置文件：
```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

编辑 `.env` 文件，填入您的 API Key：
```ini
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

#### 5. 启动应用

```bash
python app.py
```

访问 `http://localhost:5000` 即可使用系统。

## 📂 项目结构

```
risk-assessment/
├── app.py                    # Flask 主应用入口
├── deep_research.py          # 网络检索与信息抓取模块
├── evaluation_engine.py      # 核心评估引擎（多智能体协作）
├── llm_client.py             # DeepSeek API 客户端封装
├── expert_matcher.py         # 专家匹配算法
├── experts.json              # 100+专家知识库
├── evaluation_metrics.json   # 评分指标与规则定义
├── templates/
│   └── index.html            # 前端单页应用（SPA）
├── .env.example              # 环境变量模板
├── .gitignore                # Git忽略文件（保护敏感信息）
├── requirements.txt          # Python依赖清单
└── setup_github.bat          # GitHub仓库连接脚本（可选）
```

## 🔒 安全与隐私

### ✅ 已防护的敏感信息

- `.env` 文件已被 `.gitignore` **自动排除**，不会上传到 GitHub
- 所有 API Key 均通过环境变量读取，**不硬编码**在代码中
- 前端代码**不包含**任何密钥或敏感配置

### 📋 上传前安全检查清单

在推送到 GitHub 前，请确认：

- [ ] `.env` 文件是否被 Git 忽略（运行 `git status` 检查）
- [ ] `.env.example` 中是否只包含占位符，无真实密钥
- [ ] 所有密钥是否通过 `os.getenv()` 读取
- [ ] 前端 HTML/JS 文件中是否无硬编码的 API Key

## 📤 发布到 GitHub

### 方式一：使用自动化脚本（Windows）

1. 在 GitHub 创建名为 `risk-assessment` 的**空仓库**（不要初始化 README）
2. 双击运行 `setup_github.bat`
3. 按提示输入您的 GitHub 用户名

### 方式二：手动推送

```bash
# 1. 在 GitHub 创建空仓库后，复制仓库地址

# 2. 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/risk-assessment.git

# 3. 重命名分支为 main
git branch -M main

# 4. 推送代码
git push -u origin main
```

## 🌐 部署到云平台（可选）

### Vercel 部署

1. 在 Vercel 导入您的 GitHub 仓库
2. 在项目设置中添加环境变量 `DEEPSEEK_API_KEY`
3. 部署完成后即可访问

### Railway / Render 部署

类似步骤，确保在平台环境变量中配置 `DEEPSEEK_API_KEY`。

## 📄 开源协议

MIT License - 详见 [LICENSE](LICENSE) 文件

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

---

**⚠️ 重要提醒**: 请勿将包含真实 API Key 的 `.env` 文件提交到版本控制系统。
