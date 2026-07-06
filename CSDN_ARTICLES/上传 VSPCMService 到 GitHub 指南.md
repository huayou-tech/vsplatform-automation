# 上传 VSPCMService 到 GitHub 完整指南

## 📋 准备工作清单

### 1. GitHub 账号准备

- [ ] 已注册 GitHub 账号（https://github.com）
- [ ] 已配置 SSH密钥（可选，用于免密推送）
- [ ] 已创建 Personal Access Token（推荐）

**创建 Personal Access Token步骤**：
1. 登录 GitHub → Settings → Developer settings
2. Personal access tokens → Tokens (classic)
3. Generate new token (classic)
4. 勾选 `repo` 权限
5. 生成并复制 Token（只显示一次）

### 2. Git 环境安装

**下载 Git**：https://git-scm.com/download/win

**安装后验证**：
```bash
git --version
# 应输出：git version 2.x.x.windows.x
```

**配置用户信息**：
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 3. 在 GitHub 创建空仓库

1. 登录 GitHub，点击右上角 "+" → "New repository"
2. 填写仓库信息：
   - **Repository name**: `vsp-cm-service`
   - **Description**: "VSPCMService - 设备管控核心服务（华又科技视频监控平台）"
   - **Visibility**: Public（开源）或 Private（私有）
   - **Initialize**: ❌ 不要勾选 "Add a README file"
3. 点击 "Create repository"

**记录仓库 URL**（两种格式）：
- HTTPS: `https://github.com/YOUR_USERNAME/vsp-cm-service.git`
- SSH: `git@github.com:YOUR_USERNAME/vsp-cm-service.git`

---

## 🚀 上传方法（三种任选其一）

### 方法一：使用自动化脚本（推荐⭐）

**步骤**：

1. **打开项目根目录**
   ```
   cd e:\华又科技\VSS\VSPlatform
   ```

2. **运行批处理脚本**
   ```cmd
   upload_cmpservice.bat
   ```

3. **按提示操作**
   - 脚本会自动复制项目文件到临时目录
   - 初始化 Git 仓库
   - 添加并提交所有文件
   
4. **关联远程仓库**
   - 当提示是否关联远程仓库时，输入 `y`
   - 输入仓库 URL：`https://github.com/YOUR_USERNAME/vsp-cm-service.git`
   - 输入GitHub 用户名和 Token（或密码）

5. **等待推送完成**
   ```
   ✓ 推送成功！
   恭喜！VSPCMService 已成功上传到GitHub
   ```

**优点**：
- ✅ 全自动处理中文路径
- ✅ 自动检查环境依赖
- ✅ 友好的交互式提示
- ✅ 支持断点续传

---

### 方法二：手动命令行操作

**步骤**：

1. **进入项目目录**
   ```powershell
   cd "e:\华又科技\VSS\VSPlatform\HYCMService\VSPCMService"
   ```

2. **初始化 Git 仓库**
   ```bash
   git init
   ```

3. **添加所有文件**
   ```bash
   git add .
   ```

4. **提交更改**
   ```bash
   git commit -m "Initial commit: VSPCMService设备管控核心服务"
   ```

5. **关联远程仓库**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/vsp-cm-service.git
   ```

6. **推送到 GitHub**
   ```bash
   git push -u origin master
   ```

**注意事项**：
- ⚠️ 如果遇到中文路径问题，请使用方法一的脚本
- ⚠️ 首次推送需要输入GitHub 账号和 Token

---

### 方法三：使用 GitHub Desktop（图形界面）

**步骤**：

1. **下载并安装 GitHub Desktop**
   - 下载地址：https://desktop.github.com/

2. **添加本地仓库**
   - File → Add local repository
   - Choose... 选择 `HYCMService\VSPCMService` 目录
   - 如果提示"Not a git repository"，点击 "Create a repository"

3. **发布到 GitHub**
   - 点击右上角 "Publish repository"
   - 填写仓库名称：`vsp-cm-service`
   - 选择 Public 或 Private
   - 点击 "Publish repository"

**优点**：
- ✅ 可视化操作，简单直观
- ✅ 自动处理 Git配置
- ✅ 适合不熟悉命令行的用户

---

## 🔍 验证上传结果

### 1. 检查 GitHub 仓库

访问：`https://github.com/YOUR_USERNAME/vsp-cm-service`

**应包含的文件**：
- ✅ NetProtocol.cpp/h
- ✅ DBInteract.cpp/h
- ✅ ServersInfo.cpp/h
- ✅ PosList.cpp/h
- ✅ ServiceManager.cpp/h
- ✅ GlobalInstance.cpp/h
- ✅ DataDef.h
- ✅ stdafx.h/cpp
- ✅ VSPCMService.vcxproj
- ✅ README.md（可选）

### 2. 克隆验证

```bash
# 在新目录克隆仓库
git clone https://github.com/YOUR_USERNAME/vsp-cm-service.git test-clone
cd test-clone

# 检查文件完整性
dir

# 尝试编译
msbuild VSPCMService.vcxproj /p:Configuration=Release
```

---

## ⚠️ 常见问题与解决方案

### Q1: 推送时认证失败

**错误信息**：
```
remote: Support for password authentication was removed on August 13, 2021.
```

**解决方案**：
1. 使用 Personal Access Token 代替密码
2. 或者配置 SSH 密钥：
   ```bash
   # 生成 SSH 密钥
   ssh-keygen -t ed25519 -C "your.email@example.com"
   
   # 查看公钥
   cat ~/.ssh/id_ed25519.pub
   
   # 复制到 GitHub: Settings → SSH and GPG keys → New SSH key
   ```

### Q2: 中文路径乱码

**错误信息**：
```
fatal: Unable to create working tree file
```

**解决方案**：
- ✅ 使用方法一的 PowerShell 脚本（已处理中文路径）
- 或设置 Git配置：
  ```bash
  git config --global core.quotepath false
  git config --global gui.encoding utf-8
  ```

### Q3: 文件过大无法推送

**错误信息**：
```
error: RPC failed; curl 56 OpenSSL SSL_read: errno 10054
```

**解决方案**：
```bash
# 增加缓冲区大小
git config --global http.postBuffer 524288000

# 分阶段推送
git add *.cpp *.h
git commit -m "Add source files"
git push origin master

git add *.vcxproj *.rc
git commit -m "Add project files"
git push origin master
```

### Q4: 忽略不必要的文件

**创建 `.gitignore` 文件**：
```gitignore
# Visual Studio 中间文件
*.obj
*.pdb
*.exe
*.dll
*.lib
*.ipdb
*.idb

# 调试文件
*.log
*.tmp

# 用户特定文件
*.user
*.suo
*.vs/

# 编译输出
Debug/
Release/
x64/
Win32/
```

---

## 📊 上传统计

成功上传后，您应该看到：

```
✅ 源代码文件：约 20 个
✅ 总代码量：约 500KB
✅ 核心模块：NetProtocol (313KB)
✅ 配置文件：VSPCMService.vcxproj
✅ 资源文件：图标、RC 文件等
```

---

## 🎯 后续步骤

### 1. 完善仓库文档

- [ ] 更新 README.md（参考模板：`README_VSPCMService_GitHub.md`）
- [ ] 添加 LICENSE 文件
- [ ] 创建 CONTRIBUTING.md（贡献指南）
- [ ] 添加 CODE_OF_CONDUCT.md（行为准则）

### 2. 配置 CI/CD（可选）

- [ ] 启用 GitHub Actions
- [ ] 配置自动编译工作流
- [ ] 设置代码质量检查

### 3. 推广源码

- [ ] 在 CSDN 发布技术文章介绍项目
- [ ] 在 LinkedIn 分享项目链接
- [ ] 加入相关技术社区推广
- [ ] 回复 Issue 和 Pull Request

---

## 📞 技术支持

如遇到问题，请：

1. 查看详细错误日志
2. 搜索 GitHub Community
3. 在项目 Issues 中提问

---

**祝您上传顺利！** 🎉

如有任何问题，欢迎随时联系。