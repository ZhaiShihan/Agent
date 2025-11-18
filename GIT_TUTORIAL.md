# Git 使用教程 - 从零开始

## 📚 目录
1. [什么是 Git？](#什么是-git)
2. [安装 Git](#安装-git)
3. [配置 Git](#配置-git)
4. [创建 Git 仓库](#创建-git-仓库)
5. [基本操作流程](#基本操作流程)
6. [在 GitHub 上创建远程仓库](#在-github-上创建远程仓库)
7. [推送代码到远程仓库](#推送代码到远程仓库)
8. [常用命令速查](#常用命令速查)
9. [常见问题解决](#常见问题解决)

---

## 什么是 Git？

Git 是一个**版本控制系统**，可以：
- 📝 记录代码的每次修改
- 🔄 回退到之前的版本
- 👥 多人协作开发
- 🌐 将代码备份到云端（GitHub/Gitee 等）

---

## 安装 Git

### Windows 系统

1. 访问 [Git 官网](https://git-scm.com/download/win)
2. 下载并安装 Git for Windows
3. 安装时保持默认选项即可
4. 安装完成后，打开 PowerShell 或 CMD，输入以下命令验证：

```bash
git --version
```

如果显示版本号（如 `git version 2.xx.x`），说明安装成功！

---

## 配置 Git

首次使用 Git 需要配置你的身份信息：

```bash
# 设置你的用户名（可以是你的真实姓名或 GitHub 用户名）
git config --global user.name "你的名字"

# 设置你的邮箱（建议使用 GitHub 注册邮箱）
git config --global user.email "your.email@example.com"
```

**查看配置：**
```bash
git config --list
```

---

## 创建 Git 仓库

### 方法一：在现有项目中初始化（你的情况）

如果你的项目文件夹还没有 Git 仓库，执行：

```bash
# 进入项目目录
cd D:\Agent

# 初始化 Git 仓库
git init
```

### 方法二：克隆现有仓库

如果你想从 GitHub 下载别人的项目：

```bash
git clone https://github.com/用户名/仓库名.git
```

---

## 基本操作流程

Git 的工作流程分为三个区域：

```
工作区（你的文件） → 暂存区（git add） → 本地仓库（git commit） → 远程仓库（git push）
```

### 步骤 1：查看状态

```bash
git status
```

这个命令会显示：
- ✅ 哪些文件已修改
- 📝 哪些文件未跟踪（新文件）
- 🟢 哪些文件已暂存

### 步骤 2：添加文件到暂存区

```bash
# 添加单个文件
git add README.md

# 添加所有修改的文件
git add .

# 添加特定目录
git add agent_graph/
```

### 步骤 3：提交到本地仓库

```bash
git commit -m "提交说明：描述你做了什么修改"
```

**提交说明示例：**
- `"初始化项目"`
- `"修复了 SQL 生成功能的 bug"`
- `"添加了新的检测功能"`
- `"更新了 README 文档"`

### 步骤 4：查看提交历史

```bash
git log
```

按 `q` 键退出日志查看。

---

## 在 GitHub 上创建远程仓库

### 步骤 1：登录 GitHub

1. 访问 [GitHub.com](https://github.com)
2. 如果没有账号，点击 "Sign up" 注册
3. 如果已有账号，点击 "Sign in" 登录

### 步骤 2：创建新仓库

1. 点击右上角的 **"+"** 号，选择 **"New repository"**
2. 填写仓库信息：
   - **Repository name**: 仓库名称（如 `Agent`）
   - **Description**: 项目描述（可选）
   - **Public/Private**: 选择公开或私有
   - ⚠️ **不要**勾选 "Initialize this repository with a README"（因为你本地已有代码）
3. 点击 **"Create repository"**

### 步骤 3：获取仓库地址

创建完成后，GitHub 会显示仓库地址，类似：
- HTTPS: `https://github.com/你的用户名/Agent.git`
- SSH: `git@github.com:你的用户名/Agent.git`

**新手建议使用 HTTPS 地址。**

---

## 推送代码到远程仓库

### 步骤 1：添加远程仓库地址

```bash
# 如果还没有远程仓库，添加一个
git remote add origin https://github.com/你的用户名/Agent.git

# 查看远程仓库配置
git remote -v
```

**注意：** 如果你的项目已经有远程仓库（如 `origin`），可以跳过这一步。

### 步骤 2：推送代码

```bash
# 第一次推送（设置上游分支）
git push -u origin master

# 或者如果你的默认分支是 main
git push -u origin main
```

**之后每次推送，只需要：**
```bash
git push
```

### 步骤 3：输入认证信息

- **如果使用 HTTPS**：会提示输入用户名和密码
  - 用户名：你的 GitHub 用户名
  - 密码：需要使用 **Personal Access Token**（不是 GitHub 密码）
  
  **如何获取 Token：**
  1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
  2. 点击 "Generate new token"
  3. 勾选 `repo` 权限
  4. 生成后复制 Token（只显示一次！）
  5. 推送时，密码处粘贴 Token

- **如果使用 SSH**：需要先配置 SSH 密钥（对新手较复杂，建议先用 HTTPS）

---

## 常用命令速查

### 基础命令

```bash
# 查看状态
git status

# 添加文件
git add .                    # 添加所有文件
git add 文件名                # 添加单个文件

# 提交
git commit -m "提交说明"

# 推送
git push                     # 推送到远程仓库
git push origin master       # 推送到指定分支

# 拉取（从远程仓库下载更新）
git pull

# 查看提交历史
git log
git log --oneline            # 简洁版历史
```

### 分支操作

```bash
# 查看分支
git branch

# 创建新分支
git branch 分支名

# 切换分支
git checkout 分支名

# 创建并切换分支
git checkout -b 分支名
```

### 撤销操作

```bash
# 撤销工作区的修改（未 add 的文件）
git restore 文件名

# 取消暂存（已 add 但未 commit）
git restore --staged 文件名

# 修改最后一次提交的说明
git commit --amend -m "新的提交说明"
```

---

## 完整工作流程示例

假设你修改了代码，想要推送到 GitHub：

```bash
# 1. 查看修改了哪些文件
git status

# 2. 添加所有修改的文件到暂存区
git add .

# 3. 提交到本地仓库
git commit -m "更新了 SQL 生成功能"

# 4. 推送到远程仓库
git push
```

---

## 常见问题解决

### 问题 1：推送时提示 "Authentication failed"

**解决方案：**
- 使用 Personal Access Token 代替密码
- 或者配置 SSH 密钥

### 问题 2：推送时提示 "Updates were rejected"

**原因：** 远程仓库有新的提交，你的本地代码不是最新的。

**解决方案：**
```bash
# 先拉取远程更新
git pull

# 解决可能的冲突后，再推送
git push
```

### 问题 3：想忽略某些文件（如数据库、模型文件）

**解决方案：**
编辑项目根目录的 `.gitignore` 文件，添加要忽略的文件或文件夹：

```
# 忽略数据库文件
*.db

# 忽略某个文件夹
models/
```

### 问题 4：提交了错误的文件，想撤销

```bash
# 如果还没 push，可以修改最后一次提交
git commit --amend

# 如果已经 push，需要强制推送（谨慎使用！）
git push --force
```

---

## 下一步学习

- 📖 [Git 官方文档](https://git-scm.com/doc)
- 🎓 [GitHub 官方教程](https://docs.github.com/zh/get-started)
- 🎥 观看 Git 视频教程

---

## 快速参考卡片

```
工作流程：
修改代码 → git add . → git commit -m "说明" → git push

查看状态：git status
查看历史：git log
拉取更新：git pull
```

**记住：先 add，再 commit，最后 push！** 🚀

