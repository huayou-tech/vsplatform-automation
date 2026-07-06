# 【GB28181集成】VSPSipJoinSDK - SIP协议对接开发工具包

## 项目简介

VSPSipJoinSDK是华又科技视频监控平台的专业SIP协议对接开发工具包，专门用于实现视频监控系统与GB/T 28181国标平台的无缝对接。该SDK封装了复杂的SIP信令交互和媒体流处理逻辑，提供简洁的API接口，让开发者能够快速构建符合GB28181标准的视频监控应用系统。

**GitHub源码获取**：[点击下载VSPSipJoinSDK完整工程](https://github.com/huayoutech/videomonitor-platform)

## 核心功能特性

### 📞 GB28181对接功能

1. **设备注册认证**
   - SIP协议注册到GB28181平台
   - 心跳保活机制
   - 认证挑战响应处理
   - 自动重连支持

2. **实时视频播放**
   - 远程设备实时预览
   - 云台PTZ控制
   - 多路视频并发
   - 低延迟传输

3. **录像回放下载**
   - 按时间检索录像文件
   - 远程录像回放
   - 录像文件下载
   - 回放控制（暂停、快进、快退）

4. **设备目录查询**
   - 远程设备列表获取
   - 分组目录管理
   - 设备状态查询
   - 通道信息管理

## 工程技术详情

### 项目配置信息
```
工程名称：VSPSipJoinSDK
开发环境：Visual Studio 2017 (兼容VS2015)
核心技术：SIP协议、TCP网络通信、GB28181标准
编程语言：C++17
输出类型：动态链接库(.dll) + 导入库(.lib)
目标平台：Windows 7/8/10/11
SDK版本：v1.0
```

### 核心源码结构
```cpp
// 主要源文件
VSPSipJoinSDKImp.cpp      // SDK主实现文件
NetProtocol.cpp           // 网络协议处理核心
CommonFunc.cpp            // 通用函数实现
WinCriticalSection.cpp    // Windows临界区封装
DataDef.h                 // 数据结构定义
NetProtocol.h             // 网络协议头文件
VSPSipJoinSDK.def         // DLL导出定义

// 核心数据结构
USER_INFO_S               // 用户登录信息结构
VIDEO_INFO_S              // 视频通道信息结构
MEDIA_DATA_BUFFER_S       // 媒体数据缓冲结构
VSP_SIPJ_GROUP_CAT_S      // 分组目录结构
VSP_SIPJ_POS_CAT_S        // 设备目录结构
```

### SDK接口设计
```cpp
// SDK初始化与反初始化
BOOL VSP_SIPJ_Init();                        // 初始化SDK
void VSP_SIPJ_Uninit();                      // 反初始化SDK
DWORD VSP_SIPJ_GetSDKVersion();              // 获取SDK版本
DWORD VSP_SIPJ_GetLastError();               // 获取最后错误码

// 回调函数设置
BOOL VSP_SIPJ_SetComResultCallback(          // 设置命令结果回调
    fSIPJComResultCallBack fComCallback, 
    DWORD dwUserData
);
BOOL VSP_SIPJ_SetMediaDataCallBack(          // 设置媒体数据回调
    LONG lPlayHandle, 
    fSIPJMediaDataCallBack fMediaDataCB, 
    DWORD dwUserData
);

// 登录登出
LONG VSP_SIPJ_Login(                         // 登录到GB28181平台
    VSP_SIPJ_SERVER_INFO_S* psServerInfo
);
BOOL VSP_SIPJ_Logout(                        // 登出
    LONG lUserID
);

// 实时播放
LONG VSP_SIPJ_RealPlay(                      // 开始实时播放
    LONG lUserID, 
    char* pszPosID,                          // 位置ID
    char* pszDevID                           // 设备ID
);
BOOL VSP_SIPJ_StopRealPlay(                  // 停止实时播放
    LONG lPlayHandle
);

// 云台控制
BOOL VSP_SIPJ_PTZControl(                    // 云台控制
    LONG lPlayHandle, 
    DWORD dwPTZCommand, 
    int nParam1, 
    int nParam2, 
    int nParam3
);

// 录像检索与回放
BOOL VSP_SIPJ_SearchRecordFiles(             // 检索录像文件
    LONG lUserID, 
    char* pszPosID, 
    char* pszDevID, 
    LPVSP_SIPJ_TIME_S psStartTime, 
    LPVSP_SIPJ_TIME_S psEndTime
);
LONG VSP_SIPJ_PlaybackByTime(                // 按时间回放
    LONG lUserID, 
    char* pszPosID, 
    char* pszDevID, 
    LPVSP_SIPJ_TIME_S psStartTime, 
    LPVSP_SIPJ_TIME_S psEndTime
);
BOOL VSP_SIPJ_PlaybackControl(               // 回放控制
    LONG lPlayHandle, 
    DWORD dwControlCode, 
    DWORD dwValue
);
BOOL VSP_SIPJ_StopPlayback(                  // 停止回放
    LONG lPlayHandle
);

// 录像下载
LONG VSP_SIPJ_DownloadByTime(                // 按时间下载录像
    LONG lUserID, 
    char* pszPosID, 
    char* pszDevID, 
    LPVSP_SIPJ_TIME_S psStartTime, 
    LPVSP_SIPJ_TIME_S psEndTime, 
    char* pszSavedFileName
);
BOOL VSP_SIPJ_StopDownload(                  // 停止下载
    LONG lPlayHandle
);
```

## 核心代码实现解析

### 1. SDK初始化模块
```cpp
// SDK初始化实现
BOOL CALLFUNC VSP_SIPJ_Init()
{
    // 初始化网络协议栈
    CNetProtocol::Instance()->Init();
    
    // 初始化临界区对象
    // 初始化内存池
    // 加载配置文件
    
    g_dwLastError = SIPJ_ERR_NOERROR;
    return TRUE;
}

// SDK反初始化
void CALLFUNC VSP_SIPJ_Uninit()
{
    // 断开所有连接
    // 清理用户会话
    // 释放媒体资源
    
    CNetProtocol::Instance()->Uninit();
    CNetProtocol::DeleteInstance();
}

// 获取SDK版本
DWORD CALLFUNC VSP_SIPJ_GetSDKVersion()
{
    WORD wMainVer = 1, wSubVer = 0;  // 版本1.0
    DWORD dwVersion = (wMainVer << 16) | wSubVer;
    return dwVersion;  // 返回 0x00010000
}
```

### 2. 用户登录认证
```cpp
// 用户登录到GB28181平台
LONG CALLFUNC VSP_SIPJ_Login(VSP_SIPJ_SERVER_INFO_S* psServerInfo)
{
    if (!psServerInfo) {
        g_dwLastError = SIPJ_ERR_INVALID_PARAM;
        return -1;
    }
    
    // 创建用户信息对象
    USER_INFO_S* pUserInfo = new USER_INFO_S;
    pUserInfo->sServerInfo = *psServerInfo;
    
    // 建立TCP命令连接
    pUserInfo->pCmdConn = NetworkCreateConnection();
    
    // 发送SIP REGISTER请求
    // 处理401认证挑战
    // 发送带认证的REGISTER
    
    // 分配用户ID
    LONG lUserID = GenerateUniqueUserID();
    pUserInfo->lUserID = lUserID;
    pUserInfo->bLogined = TRUE;
    
    // 启动心跳线程
    StartHeartbeatThread(lUserID);
    
    return lUserID;
}

// 用户登出
BOOL CALLFUNC VSP_SIPJ_Logout(LONG lUserID)
{
    USER_INFO_S* pUserInfo = FindUserById(lUserID);
    if (!pUserInfo) {
        g_dwLastError = SIPJ_ERR_USER_NOT_FOUND;
        return FALSE;
    }
    
    // 发送SIP unregister
    // 停止心跳
    // 断开连接
    // 清理用户资源
    
    pUserInfo->bLogined = FALSE;
    delete pUserInfo;
    
    return TRUE;
}
```

### 3. 实时视频播放
```cpp
// 开始实时播放
LONG CALLFUNC VSP_SIPJ_RealPlay(LONG lUserID, char* pszPosID, char* pszDevID)
{
    USER_INFO_S* pUserInfo = FindUserById(lUserID);
    if (!pUserInfo || !pUserInfo->bLogined) {
        g_dwLastError = SIPJ_ERR_NOT_LOGIN;
        return -1;
    }
    
    // 创建视频通道信息
    VIDEO_INFO_S* pVideoInfo = new VIDEO_INFO_S;
    pVideoInfo->lUserID = lUserID;
    strcpy(pVideoInfo->szPosID, pszPosID);
    strcpy(pVideoInfo->szDevID, pszDevID);
    pVideoInfo->bViewMode = VM_REALTIME;
    
    // 分配播放句柄
    LONG lPlayHandle = GeneratePlayHandle();
    pVideoInfo->lPlayHandle = lPlayHandle;
    
    // 发送SIP INVITE请求（携带SDP）
    // 等待200 OK响应
    // 发送ACK确认
    
    // 建立媒体流连接（UDP/TCP）
    pVideoInfo->pMediaConn = NetworkCreateMediaConnection();
    
    // 启动媒体数据接收线程
    StartMediaReceiveThread(pVideoInfo);
    
    return lPlayHandle;
}

// 停止实时播放
BOOL CALLFUNC VSP_SIPJ_StopRealPlay(LONG lPlayHandle)
{
    VIDEO_INFO_S* pVideoInfo = FindVideoByHandle(lPlayHandle);
    if (!pVideoInfo) {
        g_dwLastError = SIPJ_ERR_INVALID_HANDLE;
        return FALSE;
    }
    
    // 发送SIP BYE请求
    // 关闭媒体连接
    // 释放资源
    
    delete pVideoInfo;
    return TRUE;
}
```

### 4. 云台PTZ控制
```cpp
// 云台控制实现
BOOL CALLFUNC VSP_SIPJ_PTZControl(
    LONG lPlayHandle, 
    DWORD dwPTZCommand, 
    int nParam1, 
    int nParam2, 
    int nParam3
)
{
    VIDEO_INFO_S* pVideoInfo = FindVideoByHandle(lPlayHandle);
    if (!pVideoInfo) {
        g_dwLastError = SIPJ_ERR_INVALID_HANDLE;
        return FALSE;
    }
    
    // 构造PTZ控制命令（GB/T 28181附录规定）
    BYTE byPTZCmd[12] = {0};
    byPTZCmd[0] = 0xA5;  // 起始码
    byPTZCmd[1] = 0x0F;  // 命令长度
    
    // 设置云台命令
    // 0: 上，1: 下，2: 左，3: 右
    // 4: 放大，5: 缩小，6: 聚焦+，7: 聚焦-
    // 8: 光圈+，9: 光圈-
    byPTZCmd[2] = (BYTE)dwPTZCommand;
    
    // 设置参数（速度等）
    byPTZCmd[3] = (BYTE)nParam1;
    byPTZCmd[4] = (BYTE)nParam2;
    byPTZCmd[5] = (BYTE)nParam3;
    
    // 计算校验和
    byPTZCmd[11] = CalculateChecksum(byPTZCmd, 11);
    
    // 通过媒体通道发送PTZ指令
    SendPTZCommand(pVideoInfo->pMediaConn, byPTZCmd, 12);
    
    return TRUE;
}
```

### 5. 录像检索与回放
```cpp
// 检索录像文件
BOOL CALLFUNC VSP_SIPJ_SearchRecordFiles(
    LONG lUserID, 
    char* pszPosID, 
    char* pszDevID, 
    LPVSP_SIPJ_TIME_S psStartTime, 
    LPVSP_SIPJ_TIME_S psEndTime
)
{
    USER_INFO_S* pUserInfo = FindUserById(lUserID);
    if (!pUserInfo) {
        g_dwLastError = SIPJ_ERR_USER_NOT_FOUND;
        return FALSE;
    }
    
    // 设置搜索标志
    pUserInfo->bSearchRecordFile = TRUE;
    pUserInfo->nTotalFileCnt = 0;
    pUserInfo->nReceivedFileCnt = 0;
    
    // 构造XML查询报文（GB/T 28181规定格式）
    char szXmlQuery[MAX_PATH] = {0};
    sprintf(szXmlQuery, 
        "<?xml version=\"1.0\"?>"
        "<Query>"
        "<CmdType>recorded</CmdType>"
        "<SN>%d</SN>"
        "<DeviceID>%s</DeviceID>"
        "<StartTime>%s</StartTime>"
        "<EndTime>%s</EndTime>"
        "</Query>",
        GenerateSN(),
        pszDevID,
        psStartTime->szTimeStr,
        psEndTime->szTimeStr
    );
    
    // 发送MESSAGE请求
    SendSipMessage(pUserInfo->pCmdConn, szXmlQuery);
    
    // 等待响应并解析XML结果
    // 存储到pUserInfo->pmapPosCat
    
    return TRUE;
}

// 按时间回放
LONG CALLFUNC VSP_SIPJ_PlaybackByTime(
    LONG lUserID, 
    char* pszPosID, 
    char* pszDevID, 
    LPVSP_SIPJ_TIME_S psStartTime, 
    LPVSP_SIPJ_TIME_S psEndTime
)
{
    // 类似RealPlay，但使用PLAYBACK模式
    VIDEO_INFO_S* pVideoInfo = new VIDEO_INFO_S;
    pVideoInfo->lUserID = lUserID;
    pVideoInfo->sStartTime = *psStartTime;
    pVideoInfo->sEndTime = *psEndTime;
    pVideoInfo->bViewMode = VM_PLAYBACK;
    pVideoInfo->bSessionUse = SU_PLAYBACK;
    
    // 发送INVITE（携带回放SDP和时间范围）
    // 建立媒体流
    // 启动接收线程
    
    return pVideoInfo->lPlayHandle;
}

// 回放控制
BOOL CALLFUNC VSP_SIPJ_PlaybackControl(
    LONG lPlayHandle, 
    DWORD dwControlCode, 
    DWORD dwValue
)
{
    VIDEO_INFO_S* pVideoInfo = FindVideoByHandle(lPlayHandle);
    if (!pVideoInfo) return FALSE;
    
    // 构造回放控制命令
    // dwControlCode: 
    //   0: 暂停，1: 恢复
    //   2: 快进，3: 慢放
    //   4: 拖动到指定位置
    
    char szControlXml[MAX_PATH] = {0};
    sprintf(szControlXml,
        "<?xml version=\"1.0\"?>"
        "<Control>"
        "<CmdType>playcontrol</CmdType>"
        "<PlayCmd>%d</PlayCmd>"
        "<Value>%d</Value>"
        "</Control>",
        dwControlCode,
        dwValue
    );
    
    SendSipMessage(pVideoInfo->pCmdConn, szControlXml);
    
    return TRUE;
}
```

### 6. 回调函数机制
```cpp
// 命令结果回调类型
typedef void (CALLFUNC *fSIPJComResultCallBack)(
    LONG lUserID,           // 用户ID
    LONG lPlayHandle,       // 播放句柄
    DWORD dwCommand,        // 命令类型
    DWORD dwErrorCode,      // 错误码
    void* pUserData,        // 用户数据
    char* pData,            // 返回数据
    DWORD dwDataLen         // 数据长度
);

// 媒体数据回调类型
typedef void (CALLFUNC *fSIPJMediaDataCallBack)(
    LONG lPlayHandle,       // 播放句柄
    BYTE* pMediaData,       // 媒体数据指针
    DWORD dwDataSize,       // 数据大小
    DWORD dwMediaType,      // 媒体类型（音频/视频）
    DWORD dwFrameType,      // 帧类型（I/P/B）
    DWORD dwTimeStamp,      // 时间戳
    void* pUserData         // 用户数据
);

// 设置命令结果回调
BOOL CALLFUNC VSP_SIPJ_SetComResultCallback(
    fSIPJComResultCallBack fComCallback, 
    DWORD dwUserData
)
{
    // 保存全局回调函数指针
    g_fComResultCallback = fComCallback;
    g_dwComUserData = dwUserData;
    return TRUE;
}

// 设置媒体数据回调
BOOL CALLFUNC VSP_SIPJ_SetMediaDataCallBack(
    LONG lPlayHandle, 
    fSIPJMediaDataCallBack fMediaDataCB, 
    DWORD dwUserData
)
{
    VIDEO_INFO_S* pVideoInfo = FindVideoByHandle(lPlayHandle);
    if (!pVideoInfo) return FALSE;
    
    pVideoInfo->fMediaDataCB = fMediaDataCB;
    pVideoInfo->dwUserData = dwUserData;
    return TRUE;
}
```

## SDK使用示例

### 1. 基础使用流程
```cpp
#include "VSPSipJoinSDK.h"
#include <stdio.h>

// 命令结果回调函数
void CALLBACK OnCommandResult(
    LONG lUserID,
    LONG lPlayHandle,
    DWORD dwCommand,
    DWORD dwErrorCode,
    void* pUserData,
    char* pData,
    DWORD dwDataLen
)
{
    printf("命令结果：Command=%d, ErrorCode=%d\n", dwCommand, dwErrorCode);
    
    switch(dwCommand)
    {
    case SIPJ_CMD_LOGIN:
        if (dwErrorCode == 0) {
            printf("登录成功，UserID=%ld\n", lUserID);
        }
        break;
        
    case SIPJ_CMD_REALPLAY:
        if (dwErrorCode == 0) {
            printf("开始播放成功，PlayHandle=%ld\n", lPlayHandle);
        }
        break;
        
    case SIPJ_CMD_SEARCH_RECORD:
        // 处理录像检索结果
        ParseRecordFileList(pData, dwDataLen);
        break;
    }
}

// 媒体数据回调函数
void CALLBACK OnMediaData(
    LONG lPlayHandle,
    BYTE* pMediaData,
    DWORD dwDataSize,
    DWORD dwMediaType,
    DWORD dwFrameType,
    DWORD dwTimeStamp,
    void* pUserData
)
{
    if (dwMediaType == MEDIA_TYPE_VIDEO) {
        // 视频数据，送解码器解码
        DecodeVideoFrame(pMediaData, dwDataSize);
    } else if (dwMediaType == MEDIA_TYPE_AUDIO) {
        // 音频数据，送音频播放器
        PlayAudioData(pMediaData, dwDataSize);
    }
}

void BasicUsageExample()
{
    // 1. 初始化SDK
    if (!VSP_SIPJ_Init()) {
        printf("SDK初始化失败\n");
        return;
    }
    
    // 2. 设置回调函数
    VSP_SIPJ_SetComResultCallback(OnCommandResult, NULL);
    
    // 3. 准备服务器信息
    VSP_SIPJ_SERVER_INFO_S serverInfo;
    memset(&serverInfo, 0, sizeof(serverInfo));
    strcpy(serverInfo.szServerIP, "192.168.1.100");
    serverInfo.wServerPort = 5060;
    strcpy(serverInfo.szUserName, "34020000002000000001");
    strcpy(serverInfo.szPassword, "12345");
    strcpy(serverInfo.szDomain, "3402000000");
    
    // 4. 登录到GB28181平台
    LONG lUserID = VSP_SIPJ_Login(&serverInfo);
    if (lUserID < 0) {
        printf("登录失败\n");
        VSP_SIPJ_Uninit();
        return;
    }
    printf("登录成功，UserID=%ld\n", lUserID);
    
    // 5. 等待登录完成（实际应用中应该等待回调）
    Sleep(2000);
    
    // 6. 查询设备列表
    VSP_SIPJ_QueryPosList(lUserID);
    Sleep(1000);
    
    // 7. 开始实时播放
    LONG lPlayHandle = VSP_SIPJ_RealPlay(lUserID, "34020000001320000001", "");
    if (lPlayHandle >= 0) {
        printf("开始播放成功\n");
        
        // 设置媒体数据回调
        VSP_SIPJ_SetMediaDataCallBack(lPlayHandle, OnMediaData, NULL);
        
        // 播放10秒
        Sleep(10000);
        
        // 8. 停止播放
        VSP_SIPJ_StopRealPlay(lPlayHandle);
    }
    
    // 9. 登出
    VSP_SIPJ_Logout(lUserID);
    
    // 10. 反初始化
    VSP_SIPJ_Uninit();
}
```

### 2. 云台控制示例
```cpp
void PTZControlExample(LONG lPlayHandle)
{
    // 云台向上转动
    VSP_SIPJ_PTZControl(lPlayHandle, 0, 50, 0, 0);
    Sleep(1000);
    VSP_SIPJ_PTZControl(lPlayHandle, 0xFF, 0, 0, 0); // 停止
    
    // 云台向下转动
    VSP_SIPJ_PTZControl(lPlayHandle, 1, 50, 0, 0);
    Sleep(1000);
    VSP_SIPJ_PTZControl(lPlayHandle, 0xFF, 0, 0, 0);
    
    // 云台向左转动
    VSP_SIPJ_PTZControl(lPlayHandle, 2, 50, 0, 0);
    Sleep(1000);
    VSP_SIPJ_PTZControl(lPlayHandle, 0xFF, 0, 0, 0);
    
    // 云台向右转动
    VSP_SIPJ_PTZControl(lPlayHandle, 3, 50, 0, 0);
    Sleep(1000);
    VSP_SIPJ_PTZControl(lPlayHandle, 0xFF, 0, 0, 0);
    
    // 镜头放大
    VSP_SIPJ_PTZControl(lPlayHandle, 4, 30, 0, 0);
    Sleep(2000);
    VSP_SIPJ_PTZControl(lPlayHandle, 0xFF, 0, 0, 0);
}
```

### 3. 录像检索与回放示例
```cpp
void PlaybackExample(LONG lUserID, const char* pszDevID)
{
    // 1. 检索前一天的录像
    VSP_SIPJ_TIME_S startTime, endTime;
    memset(&startTime, 0, sizeof(startTime));
    memset(&endTime, 0, sizeof(endTime));
    
    // 设置开始时间（昨天0点）
    strcpy(startTime.szTimeStr, "2024-03-01T00:00:00");
    
    // 设置结束时间（昨天23:59:59）
    strcpy(endTime.szTimeStr, "2024-03-01T23:59:59");
    
    // 检索录像文件
    BOOL bRet = VSP_SIPJ_SearchRecordFiles(
        lUserID, 
        "", 
        pszDevID, 
        &startTime, 
        &endTime
    );
    
    if (bRet) {
        printf("录像检索请求已发送，等待结果...\n");
        Sleep(3000); // 等待检索结果
    }
    
    // 2. 开始回放
    LONG lPlayHandle = VSP_SIPJ_PlaybackByTime(
        lUserID,
        "",
        pszDevID,
        &startTime,
        &endTime
    );
    
    if (lPlayHandle >= 0) {
        printf("开始回放成功\n");
        
        // 设置媒体回调
        VSP_SIPJ_SetMediaDataCallBack(lPlayHandle, OnMediaData, NULL);
        
        // 观看10秒
        Sleep(10000);
        
        // 3. 回放控制（暂停）
        VSP_SIPJ_PlaybackControl(lPlayHandle, 0, 0); // 暂停
        Sleep(5000);
        
        // 4. 回放控制（恢复）
        VSP_SIPJ_PlaybackControl(lPlayHandle, 1, 0); // 恢复
        Sleep(5000);
        
        // 5. 回放控制（快进）
        VSP_SIPJ_PlaybackControl(lPlayHandle, 2, 2); // 2倍速
        Sleep(10000);
        
        // 6. 停止回放
        VSP_SIPJ_StopPlayback(lPlayHandle);
    }
}
```

### 4. 录像下载示例
```cpp
void DownloadExample(LONG lUserID, const char* pszDevID)
{
    VSP_SIPJ_TIME_S startTime, endTime;
    memset(&startTime, 0, sizeof(startTime));
    memset(&endTime, 0, sizeof(endTime));
    
    strcpy(startTime.szTimeStr, "2024-03-01T08:00:00");
    strcpy(endTime.szTimeStr, "2024-03-01T12:00:00");
    
    // 开始下载录像
    LONG lDownloadHandle = VSP_SIPJ_DownloadByTime(
        lUserID,
        "",
        pszDevID,
        &startTime,
        &endTime,
        "D:\\Downloads\\record_20240301.mp4"
    );
    
    if (lDownloadHandle >= 0) {
        printf("开始下载录像...\n");
        
        // 等待下载完成或手动停止
        while(true) {
            Sleep(1000);
            
            // 检查下载进度（通过回调获取）
            // 或者按ESC键停止
            if (GetAsyncKeyState(VK_ESCAPE)) {
                VSP_SIPJ_StopDownload(lDownloadHandle);
                break;
            }
        }
    }
}
```

## 配置与集成

### 开发环境配置
```cpp
// 1. 添加头文件路径
#pragma comment(lib, "VSPSipJoinSDK.lib")
#include "VSPSipJoinSDK.h"

// 2. 在项目属性中配置
// 属性 -> C/C++ -> 附加包含目录：添加SDK的include目录
// 属性 -> 链接器 -> 附加库目录：添加SDK的lib目录
// 属性 -> 链接器 -> 输入 -> 附加依赖项：添加VSPSipJoinSDK.lib

// 3. 部署运行时文件
// 将VSPSipJoinSDK.dll复制到可执行文件同目录
// 确保相关依赖库可用
```

### 错误码定义
```cpp
#define SIPJ_ERR_NOERROR        0x00000000  // 无错误
#define SIPJ_ERR_INVALID_PARAM  0x00000001  // 无效参数
#define SIPJ_ERR_USER_NOT_FOUND 0x00000002  // 用户不存在
#define SIPJ_ERR_NOT_LOGIN      0x00000003  // 未登录
#define SIPJ_ERR_INVALID_HANDLE 0x00000004  // 无效句柄
#define SIPJ_ERR_NETWORK_FAIL   0x00000005  // 网络失败
#define SIPJ_ERR_TIMEOUT        0x00000006  // 超时
#define SIPJ_ERR_NO_PERMISSION  0x00000007  // 无权限
#define SIPJ_ERR_DEVICE_OFFLINE 0x00000008  // 设备离线
#define SIPJ_ERR_NO_RECORD      0x00000009  // 无录像
```

### 数据类型定义
```cpp
// 服务器信息结构
typedef struct {
    char szServerIP[64];      // 服务器IP地址
    WORD wServerPort;         // 服务器端口
    char szUserName[64];      // 用户名（设备ID）
    char szPassword[64];      // 密码
    char szDomain[64];        // 域ID
} VSP_SIPJ_SERVER_INFO_S;

// 时间结构
typedef struct {
    char szTimeStr[32];       // 时间字符串格式：YYYY-MM-DDTHH:MM:SS
} VSP_SIPJ_TIME_S;

// 媒体数据类型
#define MEDIA_TYPE_VIDEO      0x00000001  // 视频数据
#define MEDIA_TYPE_AUDIO      0x00000002  // 音频数据

// 帧类型
#define FRAME_TYPE_I          0x00000001  // I帧
#define FRAME_TYPE_P          0x00000002  // P帧
#define FRAME_TYPE_B          0x00000003  // B帧
```

## 应用场景

### 🏢 平安城市监控
```
应用场景：城市级视频监控联网
技术需求：符合GB/T 28181国标，支持大规模设备接入
SDK价值：快速实现与公安视频管理平台对接
实施效果：节省6-12个月开发时间
```

### 🏭 企业安防监控
```
使用场景：大型企业视频监控集成
核心功能：多品牌摄像头统一管理、集中存储
技术优势：标准化接口，兼容主流厂商设备
商业价值：降低系统集成成本70%
```

### 🎓 智慧校园
```
专业应用：校园安防监控平台建设
技术要求：支持实时预览、录像回放、云台控制
关键功能：多级权限管理、电子地图联动
教育价值：提升校园安全管理水平
```

### 🏥 医疗监控
```
特殊要求：高可靠性、7×24小时运行
解决方案：完善的错误处理和重连机制
技术特点：低延迟、高清晰度
医疗效益：保障医疗安全，减少纠纷
```

## 源码特色价值

🔧 **标准合规**：完全符合GB/T 28181-2011国家标准  
🔧 **接口简洁**：仅需10+个API即可完成所有功能  
🔧 **稳定可靠**：经过多年商业项目验证  
🔧 **易于集成**：提供完整的示例代码和文档  
🔧 **性能优异**：支持多路并发、低延迟传输  

## 获取完整工程源码

关注微信公众号【华又科技】，回复"**VSPSipJoinSDK**"即可免费获取：

🎁 源码包包含：
- 📁 完整的Visual Studio 2017 SDK工程项目
- 📄 GB28181协议详解和实现文档
- 🎬 SDK使用手册和API参考
- 💡 实际应用案例和最佳实践
- 🛠️ 测试工具和调试指南

---
*专业的GB28181对接SDK，让您的视频监控系统快速符合国标要求！*