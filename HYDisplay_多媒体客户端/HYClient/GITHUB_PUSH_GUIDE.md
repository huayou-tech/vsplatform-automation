# HYClient 推送到 GitHub 指南

## 前置准备

### 1. 创建 GitHub 仓库

在 GitHub 上创建一个新的仓库（repository）：
- 访问 https://github.com/new
- 输入仓库名称，例如：`HYClient` 或 `video-monitor-client`
- 选择公开（Public）或私有（Private）
- **不要**初始化 README、.gitignore 或 license（我们已经有了）
- 点击 "Create repository"

### 2. 配置 Git 用户信息（首次使用）

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

或者仅针对当前仓库：
```bash
cd e:\华又科技\VSS\VSPlatform\HYDisplay_多媒体客户端\HYClient
git config user.name "Your Name"
git config user.email "you@example.com"
```

## 推送到 GitHub

### 方法一：使用 PowerShell 脚本（推荐）

双击运行项目根目录下的：
```
push_to_github.ps1
```

### 方法二：手动命令行操作

#### 1. 添加远程仓库

将 `<your-github-repo-url>` 替换为您的 GitHub 仓库地址：

```bash
git remote add origin https://github.com/your-username/HYClient.git
```

例如：
```bash
git remote add origin https://github.com/huayou-tech/HYClient.git
```

#### 2. 验证远程仓库配置

```bash
git remote -v
```

应该看到类似输出：
```
origin  https://github.com/huayou-tech/HYClient.git (fetch)
origin  https://github.com/huayou-tech/HYClient.git (push)
```

#### 3. 推送到 GitHub

```bash
git push -u origin master
```

系统会提示您输入 GitHub 用户名和密码。

**注意**：GitHub 现在要求使用 Personal Access Token 而不是账户密码。

### 使用 Personal Access Token

#### 创建 Token：

1. 访问 https://github.com/settings/tokens
2. 点击 "Generate new token"
3. 选择权限（至少勾选 `repo`）
4. 生成并复制 token
5. 在 push 时粘贴 token 作为密码

#### 使用 SSH（可选）

如果使用 SSH 方式：

```bash
# 设置 SSH 远程仓库
git remote set-url origin git@github.com:huayou-tech/HYClient.git

# 推送到 GitHub
git push -u origin master
```

## 验证推送成功

推送完成后，访问您的 GitHub 仓库页面，应该能看到：
- ✅ 所有源代码文件（270+ 个文件）
- ✅ .gitignore 文件
- ✅ README.md 文件
- ✅ 提交历史记录

## 已排除的文件

根据 `.gitignore` 配置，以下文件不会被上传：

- ❌ Debug/ 目录
- ❌ Release/ 目录  
- ❌ bin/ 目录
- ❌ obj/ 目录
- ❌ .vs/ 目录（Visual Studio 缓存）
- ❌ *.sdf, *.suo, *.user 等临时文件
- ❌ *.aps, *.pch, *.obj 等编译中间文件

## 后续更新

如果需要更新代码：

```bash
# 修改代码后...
git add .
git commit -m "描述你的更改"
git push
```

## 常见问题

### Q1: 推送时提示认证失败
**解决方案**：使用 Personal Access Token 代替密码

### Q2: 提示远程仓库不存在
**解决方案**：检查远程仓库 URL 是否正确

### Q3: 推送被拒绝
**解决方案**：确认您有该仓库的写入权限

---

**提示**：如有问题，请查看项目的 push_to_github.ps1 脚本获取详细帮助。
