# 部署指南

本指南帮助用户将肝癌知识库部署到GitHub。

## 前置要求

- Git已安装
- GitHub账户
- SSH密钥已配置（如需推送）

## 部署步骤

### 1. 创建GitHub仓库

访问 [https://github.com/new](https://github.com/new) 创建新仓库：

- **Repository name**: `liver-cancer-kb`
- **Description**: 基于CSCO 2024指南构建的肝癌结构化知识库
- **Visibility**: Public（公开）
- **Initialize**: 不要勾选 "Add a README file"（已有）

点击 "Create repository" 完成创建。

### 2. 配置本地Git仓库

进入知识库目录并执行以下命令：

```bash
cd /Users/wangxiaodong/WorkBuddy/liver-cancer-kb

# 初始化Git（如果尚未初始化）
git init

# 添加远程仓库地址
git remote add origin git@github.com:lockwang127/liver-cancer-kb.git

# 验证远程配置
git remote -v
```

输出应显示：
```
origin  git@github.com:lockwang127/liver-cancer-kb.git (fetch)
origin  git@github.com:lockwang127/liver-cancer-kb.git (push)
```

### 3. 提交本地文件

```bash
# 添加所有文件到暂存区
git add -A

# 提交
git commit -m "Initial commit: 肝癌知识库 v1.0.0"

# 推送分支
git push -u origin main
```

### 4. 验证部署

访问 `https://github.com/lockwang127/liver-cancer-kb` 查看仓库。

## 使用同步脚本

项目提供了自动化同步脚本：

```bash
# 进入scripts目录
cd scripts

# 运行同步脚本
python3 sync_to_github.py
```

脚本会自动检测远程仓库配置并提示相应操作。

## GitHub Pages（可选）

如需通过网页展示知识库：

1. 进入仓库 Settings > Pages
2. Source 选择 `main` 分支
3. 访问 `https://lockwang127.github.io/liver-cancer-kb`

## 本地构建与测试

### 构建知识库

```bash
python3 scripts/build_kb.py
```

成功后会生成：
- `data/kb.json` - 合并后的知识库
- `data/kb_meta.json` - 知识库元数据

### 验证格式

```bash
python3 scripts/tests/test_kb_format.py
```

### 预期输出

```
==================================================
知识库格式验证测试
==================================================

[OK] 知识库文件加载成功
[OK] 顶层结构验证通过
[OK] 知识库包含 XX 条三元组
[OK] 所有 XX 条三元组格式验证通过

==================================================
测试结果: 全部通过!
==================================================
```

## 故障排除

### SSH连接问题

测试SSH连接：
```bash
ssh -T git@github.com
```

如有问题，参考 [GitHub SSH配置指南](https://docs.github.com/zh/authentication/connecting-to-github-with-ssh)

### 推送被拒绝

如果收到 "refusing to push" 错误，可能是因为：
1. 远程仓库已有提交（初始化时勾选了README）
2. 解决方法：先拉取再推送

```bash
git pull origin main --rebase
git push -u origin main
```

## 后续更新

修改文件后，执行：

```bash
git add -A
git commit -m "描述你的更新"
git push
```

## 联系方式

如有问题，请提交 Issue。
