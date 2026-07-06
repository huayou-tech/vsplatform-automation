from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

def create_huayou_presentation():
    # 创建新的演示文稿
    prs = Presentation()
    
    # 设置幻灯片大小 (16:9宽屏)
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    # 1. 标题页
    slide = prs.slides.add_slide(prs.slide_layouts[0])  # 标题幻灯片布局
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "华又科技视频监控平台"
    subtitle.text = "模块化产品设计与商业价值\n\n创新技术 · 模块化设计 · 商业化解决方案"
    
    # 设置标题样式
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.bold = True
    title.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 102, 204)  # 蓝色
    
    # 设置副标题样式
    subtitle.text_frame.paragraphs[0].font.size = Pt(24)
    subtitle.text_frame.paragraphs[0].font.color.rgb = RGBColor(100, 100, 100)
    
    # 2. 目录页
    slide = prs.slides.add_slide(prs.slide_layouts[1])  # 标题和内容布局
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "目录"
    
    content.text = ""
    for i, item in enumerate([
        "公司与产品概述",
        "模块化产品架构", 
        "核心技术优势",
        "商业价值与市场定位",
        "各模块详细介绍",
        "客户案例与应用场景",
        "发展规划与未来展望"
    ], 1):
        content.text += f"{i}. {item}\n"
    
    # 3. 公司与产品概述
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "公司与产品概述"
    
    content.text = ("华又科技简介\n"
                   "• 专注于视频监控领域的高科技公司\n"
                   "• 致力于提供高性能、高可靠性的视频监控解决方案\n"
                   "• 采用模块化设计，支持灵活组合与定制\n\n"
                   "产品愿景\n"
                   "• 打造行业领先的视频监控平台\n"
                   "• 实现标准化、模块化、商业化\n"
                   "• 支持全球化部署与本地化运营")
    
    # 4. 模块化产品架构
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "模块化产品架构"
    
    content.text = ("五大核心模块\n\n"
                   "华音-HYVoice SIP信令网关系统\n"
                   "• 功能：SIP协议处理、设备注册管理\n"
                   "• 技术：基于libosip2，支持标准SIP协议\n\n"
                   "华流-HYStream 流媒体转发服务器\n"
                   "• 功能：视频流转发、码流转换、录像存储\n"
                   "• 技术：IOCP异步模型、零拷贝技术\n\n"
                   "华控-HYControl 统一设备管控平台\n"
                   "• 功能：设备状态监控、远程控制、配置管理\n"
                   "• 技术：多协议支持、心跳检测机制\n\n"
                   "华显-HYDisplay 多媒体客户端组件\n"
                   "• 功能：视频播放、电视墙显示、报警联动\n"
                   "• 技术：DirectUI界面框架、硬件加速\n\n"
                   "华传-HYTrans 实时数据传输引擎\n"
                   "• 功能：数据加密传输、断线重连、负载均衡\n"
                   "• 技术：自定义协议、加密算法")
    
    # 5. 核心技术优势
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "核心技术优势"
    
    content.text = ("技术亮点\n\n"
                   "IOCP异步模型\n"
                   "• Windows平台高性能网络处理\n"
                   "• 支持高并发连接\n"
                   "• 低资源消耗\n\n"
                   "零拷贝技术\n"
                   "• 减少内存拷贝次数\n"
                   "• 提升数据处理效率\n"
                   "• 降低CPU使用率\n\n"
                   "流媒体复用\n"
                   "• 一路视频源向多客户端分发\n"
                   "• 节省带宽成本\n"
                   "• 支持高并发播放\n\n"
                   "分布式架构\n"
                   "• 天然支持微服务部署\n"
                   "• 适配边缘计算场景\n"
                   "• 支持水平扩展")
    
    # 6. 商业价值与市场定位
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "商业价值与市场定位"
    
    content.text = ("目标客户群体\n\n"
                   "电信运营商\n"
                   "• 提供视频监控服务\n"
                   "• 托管式解决方案\n\n"
                   "大型安防集成商\n"
                   "• 项目定制化部署\n"
                   "• 系统集成服务\n\n"
                   "智慧城市项目方\n"
                   "• 城市级视频监控\n"
                   "• 统一管理平台\n\n"
                   "视频云服务商\n"
                   "• SaaS服务提供商\n"
                   "• 弹性扩容能力\n\n"
                   "商业模式\n"
                   "• 模块化销售：按需采购独立模块\n"
                   "• 订阅服务：按使用量计费\n"
                   "• 定制开发：特殊需求定制")
    
    # 7. 华音-HYVoice模块
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "华音-HYVoice SIP信令网关系统"
    
    content.text = ("功能特性\n"
                   "• SIP协议处理与设备注册管理\n"
                   "• 支持标准SIP协议，兼容主流设备\n"
                   "• 高并发设备注册能力\n\n"
                   
                   "技术优势\n"
                   "• 基于libosip2开源库，协议兼容性强\n"
                   "• 支持GB/T 28181标准\n"
                   "• 高可用集群部署，保障业务连续性\n\n"
                   
                   "商业价值\n"
                   "• 统一设备接入，降低集成成本\n"
                   "• 标准化接口，易于二次开发\n"
                   "• 支持多品牌设备统一管理")
    
    # 8. 华流-HYStream模块
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "华流-HYStream 流媒体转发服务器"
    
    content.text = ("功能特性\n"
                   "• 视频流转发、码流转换、录像存储\n"
                   "• 支持RTSP/RTMP/HLS等主流协议\n"
                   "• 高并发流媒体分发能力\n\n"
                   
                   "技术优势\n"
                   "• IOCP异步模型，低延迟(<500ms)\n"
                   "• 零拷贝技术，提升处理效率\n"
                   "• 流媒体复用，节省带宽成本\n\n"
                   
                   "商业价值\n"
                   "• 高并发支持(>1000路)，满足大规模部署\n"
                   "• 分布式架构，支持弹性扩容\n"
                   "• 智能码率自适应，优化用户体验")
    
    # 9. 华控-HYControl模块
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "华控-HYControl 统一设备管控平台"
    
    content.text = ("功能特性\n"
                   "• 设备状态监控、远程控制、配置管理\n"
                   "• 支持ONVIF、PSIA、SDK等多种协议\n"
                   "• 设备故障预警与诊断\n\n"
                   
                   "技术优势\n"
                   "• 多协议融合，兼容主流设备\n"
                   "• 心跳检测机制，实时监控设备状态\n"
                   "• 断线自动重连，保障连接稳定性\n\n"
                   
                   "商业价值\n"
                   "• 统一管理多品牌设备，降低运维成本\n"
                   "• 集中管控，提高管理效率\n"
                   "• 预防性维护，减少设备故障")
    
    # 10. 华显-HYDisplay模块
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "华显-HYDisplay 多媒体客户端组件"
    
    content.text = ("功能特性\n"
                   "• 视频播放、电视墙显示、报警联动\n"
                   "• 支持多屏拼接与画面分割\n"
                   "• 人性化操作界面\n\n"
                   
                   "技术优势\n"
                   "• DirectUI界面框架，界面美观流畅\n"
                   "• 硬件加速解码，支持高清视频播放\n"
                   "• 自定义布局，灵活适应不同场景\n\n"
                   
                   "商业价值\n"
                   "• 界面友好，降低培训成本\n"
                   "• 多屏显示，提高监控效率\n"
                   "• 响应迅速，提升用户体验")
    
    # 11. 华传-HYTrans模块
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "华传-HYTrans 实时数据传输引擎"
    
    content.text = ("功能特性\n"
                   "• 数据加密传输、断线重连、负载均衡\n"
                   "• 支持TCP/UDP/HTTP等多种传输协议\n"
                   "• 网络自适应，保障数据传输稳定性\n\n"
                   
                   "技术优势\n"
                   "• 自定义安全传输协议，高安全性\n"
                   "• 智能路由，优化传输路径\n"
                   "• 断线自动重连，保障数据完整性\n\n"
                   
                   "商业价值\n"
                   "• 高安全性传输，保护数据隐私\n"
                   "• 稳定传输，保障业务连续性\n"
                   "• 网络自适应，降低网络依赖")
    
    # 12. 客户案例与应用场景
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "客户案例与应用场景"
    
    content.text = ("智慧城市项目\n"
                   "• 场景：城市交通监控、公共安全\n"
                   "• 方案：华流+华控+华显组合\n"
                   "• 效果：统一管理10000+摄像头\n\n"
                   
                   "工厂生产监控\n"
                   "• 场景：生产线监控、质量检测\n"
                   "• 方案：华音+华流+华传组合\n"
                   "• 效果：实现远程监控、降低成本\n\n"
                   
                   "银行网点监控\n"
                   "• 场景：ATM监控、营业厅监管\n"
                   "• 方案：华控+华显+华传组合\n"
                   "• 效果：集中管控、安全传输\n\n"
                   
                   "教育机构监控\n"
                   "• 场景：校园安全、教学督导\n"
                   "• 方案：华音+华流+华显组合\n"
                   "• 效果：多校区统一管理")
    
    # 13. 发展规划与未来展望
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "发展规划与未来展望"
    
    content.text = ("技术发展方向\n\n"
                   "云原生架构\n"
                   "• 容器化部署\n"
                   "• 微服务治理\n"
                   "• 弹性伸缩\n\n"
                   
                   "AI智能分析\n"
                   "• 目标检测与识别\n"
                   "• 行为分析\n"
                   "• 预测性维护\n\n"
                   
                   "5G边缘计算\n"
                   "• 边缘AI处理\n"
                   "• 低延迟传输\n"
                   "• 本地化存储\n\n"
                   
                   "市场拓展计划\n"
                   "• 国内外市场深耕、行业解决方案定制\n"
                   "• 本地化产品适配、代理商渠道建设\n"
                   "• 硬件厂商合作、软件开发商联盟")
    
    # 14. 总结页 - 使用标题和内容布局
    slide = prs.slides.add_slide(prs.slide_layouts[1])  # 标题和内容布局
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "总结与联系方式"
    
    # 在内容区域添加两个文本框
    left_shape = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(5.5), Inches(5))
    left_text_frame = left_shape.text_frame
    left_text_frame.text = ("产品价值主张\n\n"
                           "• 模块化设计：按需采购，灵活组合\n"
                           "• 高性能技术：IOCP、零拷贝、流媒体复用\n"
                           "• 商业灵活性：多种销售模式，适应不同需求\n"
                           "• 全球化就绪：多语言、多时区、法规合规")
    
    right_shape = slide.shapes.add_textbox(Inches(7), Inches(1.5), Inches(5.5), Inches(5))
    right_text_frame = right_shape.text_frame
    right_text_frame.text = ("联系我们\n\n"
                            "华又科技有限公司\n\n"
                            "公司官网: www.huayoutech.com\n\n"
                            "技术支持: support@huayoutech.com\n\n"
                            "销售热线: 400-XXX-XXXX\n\n"
                            "地址: 中国·某市某区某路XX号")
    
    # 保存演示文稿
    filename = "华又科技视频监控平台介绍.pptx"
    filepath = os.path.join(os.getcwd(), filename)
    prs.save(filepath)
    
    print(f"演示文稿已创建并保存至: {filepath}")
    return filepath

if __name__ == "__main__":
    create_huayou_presentation()