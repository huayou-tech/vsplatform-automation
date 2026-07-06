# VSPCMService - 设备管控核心服务

[![Platform](https://img.shields.io/badge/platform-Windows-blue.svg)](https://github.com/huayoutech/videomonitor-platform)
[![Language](https://img.shields.io/badge/language-C%2B%2B17-green.svg)](https://github.com/huayoutech/videomonitor-platform)
[![IDE](https://img.shields.io/badge/IDE-Visual%20Studio%202017-purple.svg)](https://github.com/huayoutech/videomonitor-platform)

## 📖 项目简介

VSPCMService（Video Service Platform - Central Management Service）是**华又科技视频监控平台**的设备管控核心服务，负责整个监控系统中前端设备的注册认证、状态监控、配置管理等核心功能。该服务采用高效的 IOCP异步模型，能够稳定管理数千台设备的并发连接。

### 🔍 核心功能

- **设备注册认证**：支持 GB/T 28181 国标协议的设备接入和身份验证
- **状态实时监控**：心跳检测、在线状态管理、异常告警
- **配置集中管理**：设备参数配置、批量更新、版本控制
- **高性能架构**：IOCP异步模型，支持高并发连接

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────┐
│              VSPCMService 核心层                 │
├─────────────────────────────────────────────────┤
│  设备管理模块  │  状态监控模块  │  配置管理模块  │
├─────────────────────────────────────────────────┤
│           NetProtocol 网络协议处理层             │
├─────────────────────────────────────────────────┤
│         DBInteract 数据库交互层                  │
├─────────────────────────────────────────────────┤
│        GlobalInstance 全局实例管理层              │
└─────────────────────────────────────────────────┘
```

## 🛠️ 技术栈

- **开发语言**: C++17
- **开发环境**: Visual Studio 2017
- **核心框架**: Windows Service + IOCP异步模型
- **网络协议**: TCP/IP, HTTP, SOAP, GB/T 28181
- **数据库**: SQLite / SQL Server
- **目标平台**: Windows Server 2012+

## 📦 项目结构

```
VSPCMService/
├── README.md                    # 本说明文档
├── NetProtocol.cpp/h            # 网络协议处理核心（313KB）
├── DBInteract.cpp/h             # 数据库交互模块
├── ServersInfo.cpp/h            # 服务器信息管理
├── PosList.cpp/h                # 设备列表管理
├── ServiceManager.cpp/h         # 服务管理器
├── GlobalInstance.cpp/h         # 全局实例管理
├── RecordDBLog.cpp/h            # 日志记录模块
├── FindServer.cpp/h             # 服务器发现模块
├── DataDef.h                    # 数据结构定义
├── stdafx.h/cpp                 # 预编译头文件
└── VSPCMService.rc              # 资源文件
```

## 🚀 快速开始

### 1. 环境准备

**必需软件**：
- Visual Studio 2017 (推荐 Update 9 或更高版本)
- Windows SDK 10.0.17763.0+
- Git for Windows

**可选工具**：
- CMake 3.15+（用于自动化构建）
- Conan（C++包管理器）

### 2. 克隆项目

```bash
git clone https://github.com/huayoutech/videomonitor-platform.git
cd videomonitor-platform/VSPCMService
```

### 3. 编译项目

**方法一：使用 Visual Studio**

1. 双击打开 `VSPCMService.vcxproj`
2. 选择 `Release` 配置
3. 按 `Ctrl+Shift+B` 生成解决方案
4. 输出文件位于 `Release/` 目录

**方法二：使用 MSBuild 命令行**

```powershell
# Release 版本编译
msbuild VSPCMService.vcxproj /p:Configuration=Release /p:Platform=x64

# Debug 版本编译
msbuild VSPCMService.vcxproj /p:Configuration=Debug /p:Platform=x64
```

### 4. 部署服务

**安装为 Windows服务**：

```cmd
# 以管理员身份运行命令提示符
cd Release
VSPCMService.exe /install

# 启动服务
net start VSPCMService

# 查看服务状态
sc query VSPCMService

# 停止服务
net stop VSPCMService

# 卸载服务
VSPCMService.exe /uninstall
```

**直接运行模式**：

```cmd
# 控制台模式运行（用于调试）
VSPCMService.exe /console
```

## ⚙️ 配置说明

### 配置文件位置

```
C:\ProgramData\VSPCMService\config.xml
```

### 主要配置项

```xml
<?xml version="1.0" encoding="utf-8"?>
<VSPCMServiceConfig>
    <!-- 网络配置 -->
    <Network>
        <ListenPort>8080</ListenPort>
        <MaxConnections>5000</MaxConnections>
        <HeartbeatInterval>30</HeartbeatInterval>
    </Network>
    
    <!-- 数据库配置 -->
    <Database>
        <Type>SQLite</Type>
        <ConnectionString>data.db</ConnectionString>
        <PoolSize>20</PoolSize>
    </Database>
    
    <!-- 日志配置 -->
    <Logging>
        <Level>INFO</Level>
        <Path>D:\Logs\VSPCMService</Path>
        <MaxSize>100MB</MaxSize>
    </Logging>
</VSPCMServiceConfig>
```

## 📊 性能指标

根据实际测试数据：

| 指标 | 数值 | 测试环境 |
|------|------|----------|
| 最大并发连接数 | 5000+ | Xeon E5, 16GB RAM |
| 平均响应延迟 | <10ms | 千兆网络环境 |
| 心跳处理吞吐 | 10000次/秒 | SSD 存储 |
| 内存占用 | ~200MB | 空闲状态 |
| CPU 使用率 | <5% | 正常负载 |

## 🔧 API接口

### RESTful API（示例）

```http
# 获取设备列表
GET /api/devices?status=online&limit=100

# 查询设备详情
GET /api/devices/{deviceId}

# 更新设备配置
PUT /api/devices/{deviceId}/config
Content-Type: application/json

{
  "heartbeatInterval": 60,
  "enableRecording": true
}

# 设备状态统计
GET /api/statistics/devices
```

### SOAP Web Service

WSDL 地址：`http://localhost:8080/VSPCMService?wsdl`

## 📝 常见问题

### Q1: 服务无法启动？

**检查步骤**：
1. 确认以管理员权限运行
2. 检查端口占用情况：`netstat -ano | findstr :8080`
3. 查看事件查看器中的错误日志
4. 确认数据库文件路径正确

### Q2: 设备连接失败？

**排查方法**：
1. 检查防火墙设置，确保 8080 端口开放
2. 验证设备 IP 地址和端口配置
3. 查看 `NetProtocol.cpp` 中的网络日志
4. 确认心跳超时时间设置合理

### Q3: 编译错误？

**解决方案**：
1. 确保使用 Visual Studio 2017（不支持 VS2019+）
2. 安装 Windows SDK 10.0.17763.0 或更高版本
3. 在 VC++ 可执行文件目录中添加第三方库路径
4. 清理解决方案后重新生成

## 📄 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 👥 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📬 联系方式

- **项目主页**: https://github.com/huayoutech/videomonitor-platform
- **问题反馈**: https://github.com/huayoutech/videomonitor-platform/issues
- **邮箱**: tech@huayoutech.com

## 🙏 致谢

感谢以下开源项目的支持：

- [osip2](https://www.gnu.org/software/osip/) - SIP协议栈
- [SQLite](https://www.sqlite.org/) - 嵌入式数据库
- [Boost](https://www.boost.org/) - C++ 库

---

**华又科技** - 专业视频监控解决方案提供商