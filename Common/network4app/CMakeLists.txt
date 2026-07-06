cmake_minimum_required(VERSION 3.15)
project(network4app VERSION 2.0.0 LANGUAGES CXX)

# 设置C++标准
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# 配置类型
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE Release)
endif()

# 编译器特定设置
if(MSVC)
    # Windows特定设置
    add_compile_definitions(WIN32 _WINDOWS _USRDLL LIBNETWORK_DLL_EXPORTS)
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} /W3")
    set(CMAKE_CXX_FLAGS_DEBUG "${CMAKE_CXX_FLAGS_DEBUG} /MDd")
    set(CMAKE_CXX_FLAGS_RELEASE "${CMAKE_CXX_FLAGS_RELEASE} /MD /O2")
    
    # 链接Windows Socket库
    link_libraries(ws2_32)
else()
    # Unix/Linux特定设置
    add_compile_definitions(UNIX LINUX)
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -Wall -Wextra")
    set(CMAKE_CXX_FLAGS_DEBUG "${CMAKE_CXX_FLAGS_DEBUG} -g")
    set(CMAKE_CXX_FLAGS_RELEASE "${CMAKE_CXX_FLAGS_RELEASE} -O3")
    
    # 链接Unix系统库
    link_libraries(pthread rt)
endif()

# 包含目录
include_directories(
    ${CMAKE_CURRENT_SOURCE_DIR}/include
    ${CMAKE_CURRENT_SOURCE_DIR}/network4app
    ${CMAKE_CURRENT_SOURCE_DIR}/network4app/H
)

# 源文件列表
set(SOURCES
    network4app/AcceptorTcpSocket.cpp
    network4app/Addr.cpp
    network4app/base64.cpp
    network4app/ClientSocketUDP.cpp
    network4app/CmBase.cpp
    network4app/ConnectorDestoryEvent.cpp
    network4app/ConnectorSelect.cpp
    network4app/datablk.cpp
    network4app/KeepAliveTimer.cpp
    network4app/MessageBlock.cpp
    network4app/NetworkImpl.cpp
    network4app/NetworkTcpCon.cpp
    network4app/NetworkUdpCon.cpp
    network4app/Reactor.cpp
    network4app/ReactorRealTimeSignal.cpp
    network4app/ReactorWin32AsyncSelect.cpp
    network4app/SocketBase.cpp
    network4app/t120base.cpp
    network4app/t120bs.cpp
    network4app/TimerQueueBase.cpp
    network4app/TimerQueueOrderedList.cpp
    network4app/TimeValue.cpp
    network4app/TpDllMain.cpp
    network4app/transconpdu.cpp
    network4app/transcontcp.cpp
    network4app/transconudp.cpp
    network4app/TransportBase.cpp
    network4app/TransportDestoryEvent.cpp
    network4app/TransportTcp.cpp
    network4app/WinCriticalSection.cpp
)

# 头文件列表
set(HEADERS
    include/network4app.h
    include/VSPCLog.h
    network4app/H/AcceptorT.h
    network4app/H/AcceptorTcpSocket.h
    network4app/H/Addr.h
    network4app/H/base64.h
    network4app/H/ClientSocketUDP.h
    network4app/H/CmBase.h
    network4app/H/ConnectorDestoryEvent.h
    network4app/H/ConnectorSelect.h
    network4app/H/ConnectorTcpT.h
    network4app/H/datablk.h
    network4app/H/KeepAliveTimer.h
    network4app/H/MessageBlock.h
    network4app/H/networkbase.h
    network4app/H/NetworkImpl.h
    network4app/H/NetworkTcpCon.h
    network4app/H/NetworkUdpCon.h
    network4app/H/osdef.h
    network4app/H/platform.h
    network4app/H/Reactor.h
    network4app/H/ReactorRealTimeSignal.h
    network4app/H/ReactorWin32AsyncSelect.h
    network4app/H/SocketBase.h
    network4app/H/t120base.h
    network4app/H/t120bs.h
    network4app/H/t120defs.h
    network4app/H/TimerQueueBase.h
    network4app/H/TimerQueueOrderedList.h
    network4app/H/TimeValue.h
    network4app/H/transconapi.h
    network4app/H/transconpdu.h
    network4app/H/transcontcp.h
    network4app/H/transconudp.h
    network4app/H/TransportBase.h
    network4app/H/TransportDestoryEvent.h
    network4app/H/TransportInterface.h
    network4app/H/TransportTcp.h
    network4app/H/utilbase.h
    network4app/H/UtilityT.h
    network4app/resource.h
    network4app/WinCriticalSection.h
)

# 创建动态库
add_library(network4app SHARED ${SOURCES} ${HEADERS})

# 设置输出名称
set_target_properties(network4app PROPERTIES
    OUTPUT_NAME "network4app"
    DEBUG_POSTFIX "d"
)

# 安装规则
install(TARGETS network4app
    RUNTIME DESTINATION bin
    LIBRARY DESTINATION lib
    ARCHIVE DESTINATION lib
)

install(FILES 
    include/network4app.h
    include/VSPCLog.h
    DESTINATION include
)

# 创建pkg-config文件
configure_file(network4app.pc.in network4app.pc @ONLY)

install(FILES ${CMAKE_CURRENT_BINARY_DIR}/network4app.pc
    DESTINATION lib/pkgconfig
)