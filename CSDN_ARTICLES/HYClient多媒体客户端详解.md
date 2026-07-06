# 【桌面应用】HYClient - 功能强大的视频监控客户端软件

## 项目介绍

HYClient是华又科技视频监控平台的桌面客户端应用程序，提供了完整的视频监控、回放、云台控制等功能。该客户端采用C++开发，界面基于Duilib框架，支持多窗口布局和丰富的交互体验。

**立即获取**：关注公众号【华又科技】回复"监控客户端"

## 核心功能特性

### 🎥 视频监控功能

1. **实时视频播放**
   - 支持多画面分割显示（1/4/9/16画面）
   - 流畅的视频解码播放
   - 自适应网络带宽调节
   - 断线自动重连机制

2. **视频回放功能**
   - 历史录像检索播放
   - 时间轴精确定位
   - 快进快退倍速播放
   - 录像下载导出功能

3. **云台控制**
   - 8方向云台操控
   - 焦距光圈调节
   - 预置位设置管理
   - 巡航路径规划

### 🖥️ 界面交互设计

- **现代化UI界面**：基于Duilib的精美界面设计
- **灵活布局管理**：支持自定义窗口分割和排列
- **快捷键操作**：丰富的键盘快捷键提高操作效率
- **多语言支持**：简体中文、繁体中文、英文界面

## 系统架构

```
HYClient/
├── HYClient/              # 主程序模块
│   ├── MainFrame.cpp      # 主窗口实现
│   ├── VideoPanel.cpp     # 视频显示面板
│   ├── ControlPanel.cpp   # 控制面板
│   └── ConfigManager.cpp  # 配置管理
├── HYMClient/             # 移动端适配版本
├── HYOcxClient/           # OCX控件版本
└── docs/                  # 文档资料
```

## 核心代码实现

### 1. 视频播放核心

```cpp
// 视频播放管理器
class CVideoPlayerManager
{
private:
    std::map<int, CVideoPlayer*> m_PlayerMap;
    CVideoDecoder* m_pDecoder;
    std::thread m_DecodeThread;
    
public:
    bool StartPlay(int channelId, const std::string& streamUrl);
    void StopPlay(int channelId);
    void SetLayoutMode(LayoutMode mode);
    void CaptureFrame(int channelId, const std::string& filePath);
};

// 视频解码器
class CVideoDecoder
{
private:
    AVCodecContext* m_pCodecCtx;
    SwsContext* m_pSwsCtx;
    std::queue<AVFrame*> m_FrameQueue;
    
public:
    bool InitializeDecoder(AVCodecID codecId);
    AVFrame* DecodePacket(AVPacket* packet);
    void ConvertToRGB(AVFrame* frame, uint8_t* rgbBuffer);
};
```

### 2. 界面管理模块

```cpp
// 主窗口管理器
class CMainFrame : public WindowImplBase
{
private:
    CVideoPanel* m_pVideoPanel;
    CControlPanel* m_pControlPanel;
    CStatusBar* m_pStatusBar;
    LayoutManager* m_pLayoutManager;
    
public:
    LRESULT HandleMessage(UINT uMsg, WPARAM wParam, LPARAM lParam);
    void OnVideoDoubleClick(int channelId);
    void OnLayoutChange(LayoutMode newMode);
    void UpdateStatusBar(const std::string& statusText);
};

// 视频显示面板
class CVideoPanel : public CContainerUI
{
private:
    std::vector<CVideoChannel*> m_Channels;
    LayoutMode m_CurrentLayout;
    
public:
    void CreateChannels(int channelCount);
    void SetChannelSource(int channelId, const std::string& source);
    void UpdateChannelDisplay(int channelId, const uint8_t* frameData);
    CVideoChannel* GetChannel(int channelId);
};
```

### 3. 云台控制实现

```cpp
// 云台控制器
class CPtzController
{
private:
    std::string m_DeviceId;
    int m_ChannelId;
    CPtzProtocol* m_pProtocol;
    
public:
    bool ConnectToDevice(const std::string& deviceId);
    void MoveUp();
    void MoveDown();
    void MoveLeft();
    void MoveRight();
    void ZoomIn();
    void ZoomOut();
    void SetPreset(int presetId);
    void GotoPreset(int presetId);
};

// 云台协议处理器
class CPtzProtocol
{
public:
    virtual std::string BuildPtzCommand(PtzAction action, 
                                      int speed = 50) = 0;
    virtual bool ParsePtzResponse(const std::string& response) = 0;
};

// 具体协议实现
class CGbPtzProtocol : public CPtzProtocol
{
public:
    std::string BuildPtzCommand(PtzAction action, int speed);
    bool ParsePtzResponse(const std::string& response);
};
```

## 用户体验优化

### 1. 性能优化策略

```cpp
// 渲染优化
class CRenderOptimizer
{
private:
    IDirect3DDevice9* m_pDevice;
    IDirect3DSurface9* m_pBackBuffer;
    std::deque<RenderFrame> m_FrameCache;
    
public:
    void InitializeDirect3D(HWND hwnd);
    void RenderVideoFrame(int channelId, const uint8_t* yuvData);
    void PresentScene();
    void ClearCache();
};

// 内存管理
class CMemoryManager
{
private:
    static const size_t FRAME_BUFFER_SIZE = 1024 * 1024 * 2; // 2MB
    std::queue<uint8_t*> m_BufferPool;
    
public:
    uint8_t* AllocateBuffer();
    void ReleaseBuffer(uint8_t* buffer);
    void PreAllocateBuffers(int count);
};
```

### 2. 用户界面交互

```cpp
// 快捷键管理
class CHotkeyManager
{
private:
    std::map<int, HotkeyHandler> m_HotkeyMap;
    
public:
    void RegisterHotkey(int vkCode, HotkeyHandler handler);
    void UnregisterHotkey(int vkCode);
    bool ProcessHotkey(MSG* msg);
};

// 配置管理器
class CConfigManager
{
private:
    std::string m_ConfigFile;
    Json::Value m_ConfigRoot;
    
public:
    bool LoadConfig(const std::string& configFile);
    bool SaveConfig();
    template<typename T>
    T GetValue(const std::string& key, const T& defaultValue);
    template<typename T>
    void SetValue(const std::string& key, const T& value);
};
```

## 部署与安装

### 系统要求
```
操作系统：Windows 7/8/10/11
处理器：Intel i3或同等性能以上
内存：4GB RAM（推荐8GB）
显卡：支持DirectX 9.0c
硬盘空间：500MB可用空间
```

### 安装步骤
1. 下载安装包 `HYClient_Setup.exe`
2. 运行安装程序，按提示完成安装
3. 首次运行进行基本配置
4. 添加监控设备开始使用

### 配置文件示例
```json
{
  "server": {
    "address": "192.168.1.100",
    "port": 5060,
    "username": "admin",
    "password": "123456"
  },
  "display": {
    "default_layout": "4_channels",
    "auto_fullscreen": false,
    "show_status_bar": true
  },
  "record": {
    "auto_record": false,
    "record_path": "D:\\Recordings",
    "max_file_size": 1024
  }
}
```

## 应用场景

### 🏢 企业安防监控
- 办公楼安全监控管理
- 出入口人脸识别系统
- 停车场车辆监控
- 仓库物资安全管理

### 🏠 家庭智能安防
- 家庭实时视频监控
- 远程看家护院
- 婴儿老人看护
- 宠物活动监测

### 🏪 商业场所管理
- 商店防盗监控
- 客流量统计分析
- 员工工作状态监督
- 紧急事件快速响应

## 源码特色

✨ **界面美观现代**：Duilib框架打造专业级UI体验  
✨ **功能完整丰富**：涵盖监控系统的各种核心功能  
✨ **代码结构清晰**：模块化设计便于理解和维护  
✨ **性能优化到位**：Direct3D加速渲染，流畅体验  
✨ **扩展性强**：插件化架构支持功能扩展  

## 获取完整源码

关注微信公众号【华又科技】，回复"**视频监控客户端**"即可获得：

🎁 包含内容：
- 📁 完整的客户端源代码
- 📄 Duilib界面开发教程
- 🎬 视频播放SDK使用文档
- 💡 云台控制协议详解
- 🛠️ 安装包制作工具链

---
*如果你正在寻找一个功能完整、代码质量高的视频监控客户端项目，这个HYClient绝对值得你深入了解！*