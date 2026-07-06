# 视频监控平台CSDN文章合集

这个目录包含了华又科技视频监控平台各个工程项目的技术文章，每篇文章详细介绍了一个具体的.vcxproj工程项目的功能、技术和应用价值。

## 📊 项目概况

- **核心工程项目**: 23个
- **已撰写文章**: 16篇（持续更新中）
- **技术栈**: C++17 + Visual Studio 2017
- **应用领域**: 视频监控、安防系统、IoT设备管理

## 📝 已完成文章列表

### 🏢 核心服务工程

1. **[VSPCMService设备管控核心服务.md](./VSPCMService设备管控核心服务.md)**
   - 工程类型：Windows服务程序
   - 核心功能：设备注册认证、状态监控、配置管理
   - 技术亮点：IOCP异步模型、高并发处理

2. **[VSPMMService流媒体转发服务.md](./VSPMMService流媒体转发服务.md)**
   - 工程类型：流媒体服务器
   - 核心功能：RTSP流接收转发、视频编码处理
   - 技术亮点：Live555集成、高性能转发

3. **[VSPSipService SIP信令服务.md](./VSPSipService SIP信令服务.md)**
   - 工程类型：SIP协议服务器
   - 核心功能：GB/T 28181国标支持、信令处理
   - 技术亮点：osip2协议栈、国标合规

4. **[DeviceStatuService设备状态服务.md](./DeviceStatuService设备状态服务.md)**
   - 工程类型：设备监控服务
   - 核心功能：设备状态监控、心跳检测、异常告警
   - 技术亮点：实时状态检测、健康度评估

5. **[VQDService视频质量诊断服务.md](./VQDService视频质量诊断服务.md)**
   - 工程类型：质量诊断服务
   - 核心功能：视频质量分析、传输质量评估
   - 技术亮点：多维度质量检测、智能优化建议

### 🔄 HYRTService模块（实时传输服务）

6. **[VRS视频录制服务.md](./VRS视频录制服务.md)**
   - 工程类型：视频录制服务
   - 核心功能：实时视频录制、存储管理、回放支持
   - 技术亮点：多格式支持、智能存储策略

7. **[VSPMSSDK媒体服务SDK.md](./VSPMSSDK媒体服务SDK.md)**
   - 工程类型：开发工具包
   - 核心功能：音视频处理、流媒体传输、录制管理
   - 技术亮点：完整API接口、硬件加速支持

8. **[VTS传输服务.md](./VTS传输服务.md)**
   - 工程类型：视频传输服务
   - 核心功能：可靠传输、网络优化、QoS保障
   - 技术亮点：自适应算法、错误纠正机制

9. **[SysConfig系统配置工具.md](./SysConfig系统配置工具.md)**
   - 工程类型：配置管理工具
   - 核心功能：配置文件管理、参数设置、系统调优
   - 技术亮点：图形化界面、版本控制、远程部署

### 🖥️ 客户端工具工程

10. **[VSPSipMonitor SIP监控管理工具.md](./VSPSipMonitor SIP监控管理工具.md)**
    - 工程类型：MFC桌面应用
    - 核心功能：SIP服务监控、设备管理、信令跟踪

11. **[VSPClient多媒体客户端.md](./VSPClient多媒体客户端.md)**
    - 工程类型：Duilib桌面客户端
    - 核心功能：视频监控、录像回放、云台控制

### 🔧 基础组件工程

12. **[CommonFunc通用函数库.md](./CommonFunc通用函数库.md)**
    - 工程类型：静态库
    - 核心功能：字符串处理、文件操作、时间工具

### 📞 HYSipServer模块（SIP服务系列）

13. **[VSPSipJoinSDK SIP会议对接SDK.md](./VSPSipJoinSDK SIP会议对接SDK.md)**
    - 工程类型：会议对接SDK
    - 核心功能：SIP会议控制、媒体桥接、屏幕共享
    - 技术亮点：完整的会议API、大规模会议优化

14. **[VSPSipSDK SIP开发工具包.md](./VSPSipSDK SIP开发工具包.md)**
    - 工程类型：SIP协议SDK
    - 核心功能：SIP信令处理、会话管理、注册认证
    - 技术亮点：基于osip2协议栈、标准SIP实现

15. **[VSPSRTPSDK安全传输SDK.md](./VSPSRTPSDK安全传输SDK.md)**
    - 工程类型：安全传输SDK
    - 核心功能：SRTP/SRTCP加密、密钥管理、安全策略
    - 技术亮点：端到端加密、硬件加速支持

### 📚 系统架构文章

16. **[20260301_Windows_IOCP异步模型深度解析_高并发服务器核心技术.md](./20260301_Windows_IOCP异步模型深度解析_高并发服务器核心技术.md)**
    - 技术专题：Windows IOCP异步模型详解
    - 应用场景：高并发服务器核心技术

## 🔜 待撰写核心工程（7个）

以下为核心业务工程项目，将在后续逐步完成文章撰写：

- **视频处理系列**:
  - HYVideoAPI - 视频API接口
  - VSPVideoCapSDK - 视频采集SDK

- **视频处理系列**:
  - HYVideoAPI - 视频API接口
  - VSPVideoCapSDK - 视频采集SDK

- **网络通信SDK**:
  - VSNetSDK - 网络通信SDK
  - VSPlaySDK - 视频播放SDK
  - VSMNetSDK - 媒体网络SDK

- **注册认证模块**:
  - RegisterLib - 注册库
  - VSPRegisterTool - 注册工具

- **电视墙系统**:
  - DecodeController - 解码控制器
  - GeneralDecoder - 通用解码器
  - Net4DecodeControl - 网络解码控制

- **HYVideo系列**:
  - HYVideoAPI - 视频API接口
  - VSPVideoCapSDK - 视频采集SDK

- **网络通信SDK**:
  - VSNetSDK - 网络通信SDK
  - VSPlaySDK - 视频播放SDK
  - VSMNetSDK - 媒体网络SDK

- **注册认证模块**:
  - RegisterLib - 注册库
  - VSPRegisterTool - 注册工具

- **电视墙系统**:
  - DecodeController - 解码控制器
  - GeneralDecoder - 通用解码器
  - Net4DecodeControl - 网络解码控制

## 📚 文章特色

### 🎯 内容结构
每篇文章都包含以下核心内容：
- **项目简介**：工程背景和核心价值
- **技术详解**：关键技术实现和架构设计
- **源码分析**：核心代码结构和实现要点
- **部署指南**：编译环境和配置说明
- **应用场景**：实际使用案例和价值体现
- **获取方式**：源码下载和联系方式

### 🚀 推广策略
- 技术内容与商业价值并重
- 提供真实的工程源码和技术细节
- 引导读者关注公众号获取完整源码
- 强调项目的实用价值和学习意义

### 💡 读者收益
- 深入了解企业级视频监控系统架构
- 学习C++高级编程技巧和设计模式
- 掌握音视频处理和网络通信技术
- 获得可直接使用的完整工程项目源码

## 📥 源码获取方式

所有文章中提到的完整工程源码都可以通过以下方式获取：

1. 关注微信公众号【华又科技】
2. 发送对应工程名称关键词获取不同模块源码

3. 获取包含内容：
   - 📁 完整的Visual Studio工程项目
   - 📄 详细的技术文档和设计说明
   - 🎬 系统部署和配置教程
   - 💡 性能优化和最佳实践
   - 🛠️ 编译环境搭建指南

## ⚙️ 项目技术栈概览

```
开发环境：Visual Studio 2017
编程语言：C++17
核心框架：MFC、Duilib、Live555
第三方库：osip2、FFmpeg、Boost、OpenCV、libsrtp
协议支持：SIP、RTSP、GB/T 28181、ONVIF、SRTP
目标平台：Windows 7/8/10/11 Server
```

## 👥 适用人群

- 🎓 C++开发学习者
- 📹 音视频技术爱好者
- 🔧 监控系统开发者
- 🏢 安防行业从业者
- 👨‍💻 系统架构师

## 📅 更新计划

我们将按照以下优先级逐步完成剩余工程文章：

**第一优先级**（核心业务服务）：
- 视频处理和采集组件
- 网络通信SDK系列

**第二优先级**（工具和组件）：
- 注册认证工具
- 电视墙解码系统
- 辅助工具模块

**第三优先级**（周边系统）：
- 测试和演示程序
- 文档和示例代码

---
*持续更新中，敬请关注更多优质技术文章！*

**关注我们**：微信公众号【华又科技】
**技术交流**：tech@huayoutech.com
**项目主页**：https://github.com/huayoutech/videomonitor-platform