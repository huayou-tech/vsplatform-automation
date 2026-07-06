from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

def create_lecture1_presentation():
    # 创建新的演示文稿
    prs = Presentation()
    
    # 设置幻灯片大小 (16:9宽屏)
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    # 1. 标题页
    slide = prs.slides.add_slide(prs.slide_layouts[0])  # 标题幻灯片布局
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "第1节课：系统架构总览"
    subtitle.text = "华又科技视频监控平台 - 模块化设计与商业价值"
    
    # 设置标题样式
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.bold = True
    title.text_frame.paragraphs[0].font.color.rgb = RGBColor(0, 102, 204)  # 蓝色
    
    # 设置副标题样式
    subtitle.text_frame.paragraphs[0].font.size = Pt(20)
    subtitle.text_frame.paragraphs[0].font.color.rgb = RGBColor(100, 100, 100)
    
    # 2. 课程目标
    slide = prs.slides.add_slide(prs.slide_layouts[1])  # 标题和内容布局
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "课程目标"
    
    content.text = ("• 理解华又科技视频监控平台的整体架构\n"
                   "• 掌握模块化设计理念及其商业价值\n"
                   "• 了解五大核心模块的功能划分\n"
                   "• 学习系统架构的商业定位与市场策略")
    
    # 3. 系统架构概览
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "系统架构概览"
    
    content.text = ("华又科技视频监控平台 (VSPlatform)\n\n"
                   "整体架构分为5大核心模块:\n\n"
                   "1. 华音-HYVoice - SIP信令网关系统\n"
                   "2. 华流-HYStream - 流媒体转发服务器\n"
                   "3. 华控-HYControl - 统一设备管控平台\n"
                   "4. 华显-HYDisplay - 多媒体客户端组件\n"
                   "5. 华传-HYTrans - 实时数据传输引擎\n\n"
                   "设计理念：模块化、可独立销售、商业价值导向")
    
    # 4. 模块化设计理念
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "模块化设计理念"
    
    content.text = ("为什么采用模块化设计？\n\n"
                   "• 独立开发与部署\n"
                   "• 降低系统耦合度\n"
                   "• 支持灵活组合销售\n"
                   "• 便于维护与升级\n\n"
                   "模块化优势:\n\n"
                   "• 可独立销售的单元\n"
                   "• 标准化接口\n"
                   "• 降低客户成本\n"
                   "• 提高市场适应性")
    
    # 5. 五大核心模块详解
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "五大核心模块详解"
    
    content.text = ("华音-HYVoice (SIP信令网关)\n"
                   "• 负责SIP协议处理与设备注册管理\n"
                   "• 支持标准SIP协议，兼容主流设备\n\n"
                   
                   "华流-HYStream (流媒体转发)\n"
                   "• 视频流转发、码流转换、录像存储\n"
                   "• IOCP异步模型、零拷贝技术\n\n"
                   
                   "华控-HYControl (设备管控)\n"
                   "• 设备状态监控、远程控制、配置管理\n"
                   "• 多协议支持、心跳检测机制\n\n"
                   
                   "华显-HYDisplay (多媒体客户端)\n"
                   "• 视频播放、电视墙显示、报警联动\n"
                   "• DirectUI界面框架、硬件加速\n\n"
                   
                   "华传-HYTrans (数据传输引擎)\n"
                   "• 数据加密传输、断线重连、负载均衡\n"
                   "• 自定义协议、高安全性")
    
    # 6. 商业价值与市场定位
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "商业价值与市场定位"
    
    content.text = ("目标客户群体:\n\n"
                   "• 电信运营商\n"
                   "  - 提供视频监控服务\n"
                   "  - 托管式解决方案\n\n"
                   
                   "• 大型安防集成商\n"
                   "  - 项目定制化部署\n"
                   "  - 系统集成服务\n\n"
                   
                   "• 智慧城市项目方\n"
                   "  - 城市级视频监控\n"
                   "  - 统一管理平台\n\n"
                   
                   "• 视频云服务商\n"
                   "  - SaaS服务提供商\n"
                   "  - 弹性扩容能力")
    
    # 7. 技术架构亮点
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "技术架构亮点"
    
    content.text = ("核心技术优势:\n\n"
                   "• IOCP异步模型\n"
                   "  - Windows平台高性能网络处理\n"
                   "  - 支持高并发连接\n"
                   "  - 低资源消耗\n\n"
                   
                   "• 零拷贝技术\n"
                   "  - 减少内存拷贝次数\n"
                   "  - 提升数据处理效率\n"
                   "  - 降低CPU使用率\n\n"
                   
                   "• 流媒体复用\n"
                   "  - 一路视频源向多客户端分发\n"
                   "  - 节省带宽成本\n"
                   "  - 支持高并发播放\n\n"
                   
                   "• 分布式架构\n"
                   "  - 天然支持微服务部署\n"
                   "  - 适配边缘计算场景\n")
    
    # 8. 产品化与商业化
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "产品化与商业化"
    
    content.text = ("商业模式:\n\n"
                   "• 模块化销售\n"
                   "  - 按需采购独立模块\n"
                   "  - 灵活组合满足需求\n\n"
                   
                   "• 订阅服务\n"
                   "  - 按使用量计费\n"
                   "  - 持续技术支持\n\n"
                   
                   "• 定制开发\n"
                   "  - 特殊需求定制\n"
                   "  - 专属解决方案\n\n"
                   
                   "商业优势:\n\n"
                   "• 降低客户初始投入成本\n"
                   "• 提高部署灵活性\n"
                   "• 支持渐进式扩展")
    
    # 9. 小结
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "小结"
    
    content.text = ("本节课重点回顾:\n\n"
                   "• 华又科技视频监控平台采用模块化设计\n"
                   "• 五大核心模块各有独立功能与商业价值\n"
                   "• 技术架构优势明显，适合多种应用场景\n"
                   "• 商业模式灵活，适应不同客户需求\n\n"
                   
                   "课后思考:\n\n"
                   "• 模块化设计如何平衡灵活性与复杂性?\n"
                   "• 如何针对不同客户群体制定销售策略?")
    
    # 保存演示文稿
    filename = "第1节课_系统架构总览.pptx"
    filepath = os.path.join(os.getcwd(), filename)
    prs.save(filepath)
    
    print(f"第1节课演示文稿已创建并保存至: {filepath}")
    return filepath

if __name__ == "__main__":
    create_lecture1_presentation()