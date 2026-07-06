# 【开发利器】VSPMSSDK - 媒体服务开发工具包

## 项目简介

VSPMSSDK（Video Service Platform Media Service Software Development Kit）是华又科技视频监控平台的核心媒体服务开发工具包，为开发者提供了一套完整的音视频处理、流媒体传输、录制管理等功能的API接口。该SDK封装了复杂的底层实现，让开发者能够快速构建专业的视频监控应用。

**GitHub源码地址**：[点击下载VSPMSSDK完整工程](https://github.com/huayoutech/videomonitor-platform)

## 核心功能特性

### 🎥 媒体处理能力

1. **视频处理功能**
   - 多格式视频编解码支持
   - 实时视频流处理
   - 视频质量分析和优化
   - 视频格式转换和转码

2. **音频处理功能**
   - 多格式音频编解码
   - 音频降噪和增强
   - 音视频同步处理
   - 音频格式转换

3. **流媒体服务**
   - RTSP/RTMP协议支持
   - 流媒体转发和分发
   - 自适应码率调节
   - 负载均衡支持

## 工程技术详情

### 项目配置信息
```
工程名称：VSPMSSDK
开发环境：Visual Studio 2017
核心技术：FFmpeg、Live555、DirectShow
编程语言：C++17
输出类型：动态链接库(.dll)
目标平台：Windows 7/8/10/11
```

### 核心源码结构
```cpp
// 主要源文件
VSPMSSDK.cpp            // SDK主程序
MediaProcessor.cpp      // 媒体处理器
StreamManager.cpp       // 流管理器
RecorderSDK.cpp         // 录制SDK
Transcoder.cpp          // 转码器
FormatConverter.cpp     // 格式转换器

// 核心头文件
VSPMSSDK.h              // SDK主头文件
MediaProcessor.h        // 媒体处理接口
StreamManager.h         // 流管理接口
RecorderSDK.h           // 录制SDK接口
IVSPMSSDK.h             // SDK接口定义
```

### SDK接口设计
```cpp
// SDK核心接口定义
class IVSPMSSDK
{
public:
    // 初始化和销毁
    virtual int Initialize(const SDKConfig& config) = 0;
    virtual int Uninitialize() = 0;
    virtual bool IsInitialized() const = 0;
    
    // 视频处理接口
    virtual VideoProcessorHandle CreateVideoProcessor() = 0;
    virtual int DestroyVideoProcessor(VideoProcessorHandle handle) = 0;
    virtual int ProcessVideoFrame(VideoProcessorHandle handle, 
                                 const VideoFrame& inputFrame,
                                 VideoFrame& outputFrame) = 0;
    
    // 流媒体接口
    virtual StreamHandle CreateStream(const StreamConfig& config) = 0;
    virtual int DestroyStream(StreamHandle handle) = 0;
    virtual int StartStreaming(StreamHandle handle) = 0;
    virtual int StopStreaming(StreamHandle handle) = 0;
    
    // 录制接口
    virtual RecorderHandle CreateRecorder(const RecorderConfig& config) = 0;
    virtual int DestroyRecorder(RecorderHandle handle) = 0;
    virtual int StartRecording(RecorderHandle handle) = 0;
    virtual int StopRecording(RecorderHandle handle) = 0;
    
    // 转码接口
    virtual TranscoderHandle CreateTranscoder(const TranscodeConfig& config) = 0;
    virtual int DestroyTranscoder(TranscoderHandle handle) = 0;
    virtual int TranscodeFile(const std::string& inputFile,
                             const std::string& outputFile,
                             TranscoderHandle handle) = 0;
};
```

## 核心代码实现解析

### 1. 媒体处理器
```cpp
// 媒体处理核心类
class CMediaProcessor : public IMediaProcessor
{
private:
    AVFormatContext* m_pInputFormat;                        // 输入格式上下文
    AVFormatContext* m_pOutputFormat;                       // 输出格式上下文
    std::vector<AVCodecContext*> m_CodecContexts;           // 编解码器上下文
    ProcessingPipeline m_ProcessingPipeline;                // 处理流水线
    std::mutex m_ProcessMutex;                              // 处理互斥锁
    
public:
    bool Initialize(const MediaConfig& config);
    bool ProcessMedia(const std::string& inputFile, 
                     const std::string& outputFile);
    ProcessingResult ProcessFrame(const MediaFrame& inputFrame);
    void SetProcessingParameters(const ProcessingParams& params);
    ProcessingStats GetProcessingStatistics();
    void Cleanup();
    
private:
    bool SetupInputContext(const std::string& inputFile);
    bool SetupOutputContext(const std::string& outputFile);
    bool InitializeCodecs();
    bool ProcessStream(int streamIndex);
    void ApplyFilters(const MediaFrame& frame);
};

// 媒体配置结构
struct MediaConfig
{
    InputFormat inputFormat;                                // 输入格式
    OutputFormat outputFormat;                              // 输出格式
    VideoParams videoParams;                                // 视频参数
    AudioParams audioParams;                                // 音频参数
    ProcessingOptions options;                              // 处理选项
    std::vector<FilterConfig> filters;                      // 滤镜配置
};
```

### 2. 流管理器
```cpp
// 流管理核心类
class CStreamManager : public IStreamManager
{
private:
    std::map<StreamId, StreamSession*> m_StreamSessions;    // 流会话映射
    RTSPServer* m_pRTSPServer;                              // RTSP服务器
    std::thread m_ManagerThread;                            // 管理线程
    LoadBalancer* m_pLoadBalancer;                          // 负载均衡器
    std::mutex m_SessionMutex;                              // 会话互斥锁
    
public:
    bool Initialize(const StreamConfig& config);
    StreamId CreateStreamSession(const StreamRequest& request);
    bool DestroyStreamSession(StreamId streamId);
    bool StartStreaming(StreamId streamId);
    bool StopStreaming(StreamId streamId);
    StreamStatus GetStreamStatus(StreamId streamId);
    std::vector<StreamInfo> GetAllStreams();
    
private:
    StreamSession* CreateSession(const StreamRequest& request);
    void DestroySession(StreamId streamId);
    void ManagerThreadProc();
    void HandleClientConnection(ClientInfo clientInfo);
    void BalanceStreamLoad();
};

// 流请求结构
struct StreamRequest
{
    std::string sourceUrl;                                  // 源URL
    StreamProtocol protocol;                                // 协议类型
    VideoQuality quality;                                   // 视频质量
    int maxWidth;                                           // 最大宽度
    int maxHeight;                                          // 最大高度
    bool enableAudio;                                       // 启用音频
    ClientRequirements clientReqs;                          // 客户端要求
};
```

### 3. 录制SDK
```cpp
// 录制SDK核心类
class CRecorderSDK : public IRecorderSDK
{
private:
    std::map<RecorderId, RecordingSession*> m_RecordSessions;  // 录制会话
    StorageManager* m_pStorageManager;                      // 存储管理器
    std::mutex m_RecordMutex;                               // 录制互斥锁
    EventManager* m_pEventManager;                          // 事件管理器
    
public:
    RecorderId StartRecording(const RecordingRequest& request);
    bool StopRecording(RecorderId recorderId);
    bool PauseRecording(RecorderId recorderId);
    bool ResumeRecording(RecorderId recorderId);
    RecordingStatus GetRecordingStatus(RecorderId recorderId);
    std::string GetRecordingFilePath(RecorderId recorderId);
    std::vector<RecordingInfo> GetRecordingList(time_t startTime, 
                                               time_t endTime);
    
private:
    RecordingSession* CreateRecordingSession(const RecordingRequest& request);
    void DestroyRecordingSession(RecorderId recorderId);
    void OnRecordingEvent(RecorderId recorderId, RecordingEvent event);
    void ManageRecordingFiles();
};

// 录制请求结构
struct RecordingRequest
{
    std::string sourceUrl;                                  // 源URL
    std::string outputPath;                                 // 输出路径
    RecordingMode mode;                                     // 录制模式
    VideoFormat format;                                     // 视频格式
    time_t startTime;                                       // 开始时间
    time_t endTime;                                         // 结束时间
    size_t maxSize;                                         // 最大大小
    EventTrigger trigger;                                   // 触发事件
};
```

## SDK使用示例

### 1. 基础使用
```cpp
// SDK基础使用示例
#include "VSPMSSDK.h"

void BasicUsageExample()
{
    // 初始化SDK
    IVSPMSSDK* pSDK = CreateVSPMSSDK();
    SDKConfig config;
    config.logLevel = LOG_LEVEL_INFO;
    config.workingDir = "D:\\VSPMSSDK";
    
    if (pSDK->Initialize(config) != 0) {
        printf("SDK初始化失败\n");
        return;
    }
    
    // 创建视频处理器
    VideoProcessorHandle processor = pSDK->CreateVideoProcessor();
    if (processor == INVALID_HANDLE) {
        printf("创建视频处理器失败\n");
        pSDK->Uninitialize();
        return;
    }
    
    // 处理视频
    VideoFrame inputFrame, outputFrame;
    // ... 填充输入帧数据 ...
    
    int result = pSDK->ProcessVideoFrame(processor, inputFrame, outputFrame);
    if (result == 0) {
        printf("视频处理成功\n");
        // ... 使用处理后的帧数据 ...
    }
    
    // 清理资源
    pSDK->DestroyVideoProcessor(processor);
    pSDK->Uninitialize();
    DestroyVSPMSSDK(pSDK);
}
```

### 2. 流媒体服务使用
```cpp
// 流媒体服务使用示例
void StreamingServiceExample()
{
    IVSPMSSDK* pSDK = CreateVSPMSSDK();
    pSDK->Initialize(defaultConfig);
    
    // 创建流会话
    StreamConfig streamConfig;
    streamConfig.protocol = STREAM_PROTOCOL_RTSP;
    streamConfig.sourceUrl = "rtsp://192.168.1.100:554/stream1";
    streamConfig.maxClients = 100;
    
    StreamHandle stream = pSDK->CreateStream(streamConfig);
    if (stream != INVALID_HANDLE) {
        // 启动流服务
        if (pSDK->StartStreaming(stream) == 0) {
            printf("流服务启动成功\n");
            // ... 流服务运行中 ...
            
            // 停止流服务
            pSDK->StopStreaming(stream);
        }
        pSDK->DestroyStream(stream);
    }
    
    pSDK->Uninitialize();
    DestroyVSPMSSDK(pSDK);
}
```

### 3. 录制功能使用
```cpp
// 录制功能使用示例
void RecordingExample()
{
    IVSPMSSDK* pSDK = CreateVSPMSSDK();
    pSDK->Initialize(defaultConfig);
    
    // 配置录制参数
    RecordingRequest recordReq;
    recordReq.sourceUrl = "rtsp://camera1.local/stream";
    recordReq.outputPath = "D:\\Recordings\\";
    recordReq.mode = RECORDING_MODE_CONTINUOUS;
    recordReq.format = VIDEO_FORMAT_MP4;
    recordReq.startTime = time(nullptr);
    recordReq.endTime = recordReq.startTime + 3600; // 录制1小时
    
    // 开始录制
    RecorderHandle recorder = pSDK->StartRecording(recordReq);
    if (recorder != INVALID_HANDLE) {
        printf("录制已开始\n");
        
        // 等待录制完成或手动停止
        Sleep(30000); // 等待30秒
        
        // 停止录制
        pSDK->StopRecording(recorder);
        
        // 获取录制文件路径
        std::string filePath = pSDK->GetRecordingFilePath(recorder);
        printf("录制文件保存在: %s\n", filePath.c_str());
    }
    
    pSDK->Uninitialize();
    DestroyVSPMSSDK(pSDK);
}
```

## 配置与集成

### SDK配置文件
```xml
<?xml version="1.0" encoding="utf-8"?>
<VSPMSSDKConfig>
    <!-- 基础配置 -->
    <General>
        <LogLevel>INFO</LogLevel>
        <WorkingDirectory>D:\VSPMSSDK</WorkingDirectory>
        <TempDirectory>D:\VSPMSSDK\temp</TempDirectory>
        <MaxConcurrentOperations>10</MaxConcurrentOperations>
    </General>
    
    <!-- 媒体处理配置 -->
    <MediaProcessing>
        <DefaultVideoCodec>H264</DefaultVideoCodec>
        <DefaultAudioCodec>AAC</DefaultAudioCodec>
        <MaxVideoWidth>3840</MaxVideoWidth>
        <MaxVideoHeight>2160</MaxVideoHeight>
        <DefaultBitrate>4096</DefaultBitrate>
        <EnableHardwareAcceleration>true</EnableHardwareAcceleration>
    </MediaProcessing>
    
    <!-- 流媒体配置 -->
    <Streaming>
        <RTSPPort>554</RTSPPort>
        <RTMPPort>1935</RTMPPort>
        <MaxConcurrentStreams>100</MaxConcurrentStreams>
        <BufferSize>2097152</BufferSize>
        <EnableAdaptiveStreaming>true</EnableAdaptiveStreaming>
    </Streaming>
    
    <!-- 录制配置 -->
    <Recording>
        <DefaultFormat>MP4</DefaultFormat>
        <MaxFileSizeMB>1024</MaxFileSizeMB>
        <SegmentDurationSeconds>3600</SegmentDurationSeconds>
        <EnableCircularRecording>true</EnableCircularRecording>
    </Recording>
    
    <!-- 性能配置 -->
    <Performance>
        <ThreadCount>8</ThreadCount>
        <MemoryLimitMB>2048</MemoryLimitMB>
        <CacheSizeMB>512</CacheSizeMB>
        <EnablePrefetch>true</EnablePrefetch>
    </Performance>
</VSPMSSDKConfig>
```

### 集成开发指南
```cpp
// 项目集成步骤
// 1. 添加包含目录
#pragma comment(lib, "VSPMSSDK.lib")

// 2. 包含头文件
#include "IVSPMSSDK.h"

// 3. 链接库文件
// 在项目属性中添加VSPMSSDK.lib到附加依赖项

// 4. 部署运行时文件
// 将VSPMSSDK.dll复制到可执行文件同目录
// 确保相关依赖库(FFmpeg、Live555等)可用
```

## 性能优化要点

### 1. 硬件加速支持
```cpp
// 硬件加速管理器
class CHardwareAccelerator
{
private:
    DXVA2Manager* m_pDXVA2;                                 // DirectX视频加速
    QSVManager* m_pQSV;                                     // Intel Quick Sync
    NVENCManager* m_pNVENC;                                 // NVIDIA编码器
    std::mutex m_AccelMutex;                                // 加速互斥锁
    
public:
    bool InitializeAcceleration(AccelerationType type);
    bool IsAccelerationAvailable(AccelerationType type);
    AccelerationCaps GetAccelerationCapabilities(AccelerationType type);
    void* CreateAccelerationContext(AccelerationType type);
    void DestroyAccelerationContext(void* context);
    
private:
    bool InitializeDXVA2();
    bool InitializeQSV();
    bool InitializeNVENC();
    void DetectAvailableAccelerators();
};
```

### 2. 内存管理优化
```cpp
// SDK内存池
class CSDKMemoryPool
{
private:
    std::map<size_t, ObjectPool*> m_Pools;                  // 不同大小的对象池
    std::mutex m_PoolMutex;                                 // 池互斥锁
    size_t m_TotalAllocated;                                // 总分配量
    size_t m_TotalDeallocated;                              // 总释放量
    
public:
    void* Allocate(size_t size);
    void Deallocate(void* ptr, size_t size);
    void PreAllocatePools();
    MemoryStats GetMemoryStatistics();
    void CleanupUnusedMemory();
    
private:
    ObjectPool* GetOrCreatePool(size_t objectSize);
    void OptimizePoolSizes();
    void MonitorMemoryUsage();
};
```

## 应用场景

### 🛠️ 监控系统开发
```
开发需求：快速构建专业的视频监控系统
SDK价值：提供完整的媒体处理能力
技术优势：缩短开发周期60%以上
实施效果：降低开发成本，提升产品质量
```

### 🎬 直播平台建设
```
应用场景：网络直播平台开发
核心功能：流媒体处理、转码服务
集成便利：标准化API接口，易于集成
商业价值：快速上线，抢占市场先机
```

### 🏭 工业视觉系统
```
特殊要求：高精度视频处理、实时分析
SDK能力：专业级媒体处理算法
技术特点：稳定可靠，性能优异
应用效果：提升检测精度，降低误报率
```

## 源码特色价值

💎 **接口设计优雅**：简洁易用的API设计，降低学习成本  
💎 **功能完整强大**：涵盖音视频处理的各个方面  
💎 **性能优化出色**：支持硬件加速，处理效率高  
💎 **文档齐全完善**：详细的使用说明和示例代码  
💎 **扩展性强**：模块化架构，便于功能扩展  

## 获取完整工程源码

关注微信公众号【华又科技】，回复"**VSPMSSDK**"即可免费获取：

🎁 源码包包含：
- 📁 完整的Visual Studio 2017 SDK工程项目
- 📄 详细的API文档和开发指南
- 🎬 使用示例和最佳实践
- 💡 性能优化和硬件加速实现
- 🛠️ 集成部署和配置手册

---
*专业的媒体服务SDK，让您的视频应用开发事半功倍！*