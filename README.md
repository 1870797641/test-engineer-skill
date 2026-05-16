# test-engineer-skill

测试工程师 WorkBuddy Skill —— 帮助测试工程师快速生成测试文档、测试用例和自动化框架设计。

## 项目简介

本 Skill 为 [WorkBuddy](https://www.workbuddy.ai) 提供测试工程师领域的专业能力，覆盖从需求分析到自动化框架设计的完整测试工作流程。

## 功能清单

| 功能 | 触发词示例 | 输出格式 |
|------|-----------|----------|
| 测试计划生成 | "帮我写测试计划" | Word (.docx) |
| 测试方案生成 | "输出测试方案" | Word (.docx) |
| 需求分析 | "分析一下需求" | Word (.docx) |
| 测试用例设计 | "设计登录功能的测试用例" | Excel (.xlsx) |
| 测试点思维导图 | "帮我输出测试点思维导图" | Markdown 缩进列表 |
| 自动化框架设计 | "帮我设计 pytest 自动化框架" | Python 代码 + 项目结构 + 建议 |

## 快速上手

### 安装 Skill

**方式一：从 Release 下载（推荐）**
1. 前往 [Release 页面](https://github.com/1870797641/test-engineer-skill/releases) 下载 `test-engineer-skill.zip`
2. 打开 WorkBuddy → 设置 → Skills → 导入 Skill
3. 选择下载的 zip 文件，完成导入

**方式二：手动部署**
```bash
# 克隆仓库
git clone https://github.com/1870797641/test-engineer-skill.git

# 复制到 WorkBuddy skills 目录
cp -r test-engineer-skill/* ~/.workbuddy/skills/test-engineer/
```

### 使用示例

**生成测试计划**
```
我接了一个电商项目，需要测试用户登录、商品搜索、下单支付功能，
帮我写一下测试计划。
```

**设计测试用例**
```
帮我设计"用户登录"功能的测试用例，输出 Excel 文件。
```

**自动化框架设计**
```
帮我设计一个基于 pytest 的 Web 自动化测试框架，
主要测试登录和下单流程。
```

**输出测试点思维导图**
```
帮我输出"购物车"功能的测试点思维导图，用于导入飞书。
```

## 测试用例表格格式

生成的 Excel 测试用例表头（背景色橙色 RGB: 255,165,0）：

| 用例编号 | 一级功能 | 二级功能 | 三级功能 | 用例标题 | 前置条件 | 操作步骤 | 预期结果 | 实际结果 |
|---------|---------|---------|---------|---------|---------|---------|---------|---------|

## 思维导图格式

输出为简单缩进列表，可直接导入飞书思维导图：

```
- 登录功能
  - 正常登录
    - 用户名密码正确
    - 记住密码
  - 异常登录
    - 用户名错误
    - 密码错误
```

## 自动化框架技术栈

- Python 3.8+
- pytest
- 页面对象模型 (POM)
- Allure 报告（可选）

## 文件结构

```
test-engineer-skill/
├── SKILL.md                          # Skill 核心指令文件
├── scripts/
│   └── generate_test_cases.py        # 测试用例 Excel 生成脚本
└── references/
    └── test_document_templates.md    # 测试文档标准模板参考
```

## 前置依赖

本 Skill 依赖以下 WorkBuddy 内置 Skills：
- `docx` —— 生成 Word 文档
- `xlsx` —— 生成 Excel 文件

在 WorkBuddy 中确保这两个 Skill 已安装。

## 缺失功能（待完善）

以下功能尚未实现，欢迎贡献：

- [ ] 测试结果报告生成
- [ ] 缺陷报告模板
- [ ] 性能测试方案模板
- [ ] 安全测试方案模板
- [ ] 兼容性测试用例模板
- [ ] 自动化框架 CI/CD 配置模板

## 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## License

MIT
