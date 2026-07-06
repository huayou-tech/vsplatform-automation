# HYClient - 视频监控客户端

华又科技视频监控平台的桌面客户端应用程序，提供完整的视频监控、回放、云台控制等功能。

## 项目结构

```
HYClient/
├── VSPClient/          # 主程序模块（Visual Studio 2017 项目）
│   ├── MainFrameWnd.cpp/h    # 主窗口实现
│   ├── ExternalUI.cpp/h      # 外部 UI 接口
│   ├── PlugInfoUI.cpp/h      # 插件信息 UI
│   └── res/                  # 资源文件
├── DuiLib/             # Duilib 界面库
├── include/            # 头文件
├── lib/                # 依赖库文件
└── bin-release/        # 发布版本输出目录
```

## 核心功能

- 🎥 **实时监控**：多画面分割显示（1/4/9/16 画面）
- 📼 **视频回放**：历史录像检索、时间轴定位
- 🎮 **云台控制**：8 方向操控、预置位设置
- 🖥️ **界面交互**：基于 Duilib 的现代化 UI

## 技术栈

- **开发环境**：Visual Studio 2017
- **编程语言**：C++17
- **界面框架**：Duilib
- **目标平台**：Windows 7/8/10/Server

## 编译说明

1. 使用 Visual Studio 2017 打开 `VSPClient.sln`
2. 选择 Release 配置进行编译
3. 输出文件在 `bin-release/` 目录

## 系统要求

- Windows 7 或更高版本
- Visual C++ Redistributable 2017
- DirectX 9.0c 或更高版本

## 获取完整源码

本项目是华又科技视频监控平台的一部分，完整平台包含 23 个核心工程项目。

**GitHub 仓库**: https://github.com/huayou-tech/videomonitor-platform

## 相关项目

- [DeviceStatuService](../../HYCMService/DeviceStatuService) - 设备状态监控服务
- [VSPCMService](../../HYCMService/VSPCMService) - 设备管控核心服务
- [VSPMMService](../../HYMMService/VSPMMService) - 流媒体转发服务

## 许可证

Copyright © 2026 华又科技

---

*专业的视频监控客户端解决方案*
