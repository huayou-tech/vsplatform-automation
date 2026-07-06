from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_THEME_COLOR
import os

def create_beautiful_lecture_presentation(lecture_number, lecture_title, content_sections):
    """
    创建美化的课程PPT演示文稿
    
    参数:
    - lecture_number: 课程编号
    - lecture_title: 课程标题
    - content_sections: 包含各幻灯片内容的字典列表
    """
    # 创建新的演示文稿
    prs = Presentation()
    
    # 设置幻灯片大小 (16:9宽屏)
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    # 定义颜色方案
    primary_color = RGBColor(0, 51, 102)  # 深蓝色
    secondary_color = RGBColor(0, 102, 204)  # 中蓝色
    accent_color = RGBColor(0, 153, 153)  # 青色
    light_color = RGBColor(230, 240, 250)  # 浅蓝背景
    text_color = RGBColor(30, 30, 30)  # 深灰色文字
    
    # 1. 精美的标题页
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # 使用空白布局以获得更大设计自由度
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = light_color
    
    # 添加标题框
    title_left = Inches(1.0)
    title_top = Inches(1.5)
    title_width = Inches(11.33)
    title_height = Inches(1.5)
    
    title_box = slide.shapes.add_textbox(title_left, title_top, title_width, title_height)
    title_frame = title_box.text_frame
    title_frame.clear()
    
    # 主标题
    p = title_frame.paragraphs[0]
    p.text = f"第{lecture_number}节课：{lecture_title}"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = primary_color
    p.alignment = PP_ALIGN.CENTER
    p.font.name = '微软雅黑'
    
    # 副标题
    subtitle_para = title_frame.add_paragraph()
    subtitle_para.text = "华又科技视频监控平台 - 模块化设计与商业价值"
    subtitle_para.font.size = Pt(18)
    subtitle_para.font.color.rgb = secondary_color
    subtitle_para.alignment = PP_ALIGN.CENTER
    subtitle_para.font.name = '微软雅黑'
    
    # 添加装饰元素
    left = Inches(1.0)
    top = Inches(3.5)
    width = Inches(11.33)
    height = Inches(0.1)
    
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    fill = shape.fill
    fill.solid()
    fill.fore_color.rgb = accent_color
    
    # 添加课程信息
    info_left = Inches(2.0)
    info_top = Inches(4.0)
    info_width = Inches(9.33)
    info_height = Inches(2.0)
    
    info_box = slide.shapes.add_textbox(info_left, info_top, info_width, info_height)
    info_frame = info_box.text_frame
    info_frame.word_wrap = True
    info_frame.margin_left = Inches(0.2)
    info_frame.margin_right = Inches(0.2)
    
    info_para = info_frame.paragraphs[0]
    info_para.text = "华又科技致力于提供高性能、高可靠性的视频监控解决方案，采用模块化设计，支持灵活组合与定制，助力客户实现智慧化管理和运营。"
    info_para.font.size = Pt(16)
    info_para.font.color.rgb = text_color
    info_para.alignment = PP_ALIGN.CENTER
    info_para.font.name = '微软雅黑'
    
    # 2. 课程目标页
    if 'objectives' in content_sections:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        
        # 背景
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(245, 245, 245)
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12.33), Inches(1))
        title_frame = title_box.text_frame
        title_para = title_frame.paragraphs[0]
        title_para.text = "课程目标"
        title_para.font.size = Pt(32)
        title_para.font.bold = True
        title_para.font.color.rgb = primary_color
        title_para.alignment = PP_ALIGN.LEFT
        title_para.font.name = '微软雅黑'
        
        # 内容
        content_box = slide.shapes.add_textbox(Inches(1), Inches(1.8), Inches(11.33), Inches(5))
        content_frame = content_box.text_frame
        content_frame.word_wrap = True
        content_frame.margin_left = Inches(0.2)
        content_frame.margin_right = Inches(0.2)
        
        objectives = content_sections['objectives'].split('\n')
        for i, obj in enumerate(objectives):
            if i == 0:
                para = content_frame.paragraphs[0]
            else:
                para = content_frame.add_paragraph()
            
            para.text = obj.strip('• ')
            para.level = 0
            para.font.size = Pt(18)
            para.font.color.rgb = text_color
            para.font.name = '微软雅黑'
            para.space_after = Pt(12)
    
    # 3. 添加内容页 - 使用更美观的布局
    for section_idx, section in enumerate(content_sections.get('sections', [])):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        
        # 背景
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(250, 250, 250)
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12.33), Inches(1))
        title_frame = title_box.text_frame
        title_para = title_frame.paragraphs[0]
        title_para.text = section['title']
        title_para.font.size = Pt(28)
        title_para.font.bold = True
        title_para.font.color.rgb = secondary_color
        title_para.alignment = PP_ALIGN.LEFT
        title_para.font.name = '微软雅黑'
        
        # 添加底部装饰线
        left = Inches(0.5)
        top = Inches(1.5)
        width = Inches(12.33)
        height = Inches(0.05)
        
        shape = slide.shapes.add_shape(MSO_SHAPE.LINE_INVERSE, left, top, width, height)
        fill = shape.fill
        fill.solid()
        fill.fore_color.rgb = accent_color
        
        # 内容区域
        content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.73), Inches(5.2))
        content_frame = content_box.text_frame
        content_frame.word_wrap = True
        content_frame.margin_left = Inches(0.2)
        content_frame.margin_right = Inches(0.2)
        
        # 解析内容，区分标题和正文
        lines = section['content'].split('\n')
        for i, line in enumerate(lines):
            if i == 0:
                para = content_frame.paragraphs[0]
            else:
                para = content_frame.add_paragraph()
                
            if line.strip().endswith(':') or ':' in line and line.split(':')[0].strip() in ['核心概念', '技术特点', '职责', '优势', '应用场景', '实现机制']:
                # 标题行
                para.text = line
                para.font.size = Pt(18)
                para.font.bold = True
                para.font.color.rgb = primary_color
                para.left_indent = Inches(0.1)
            elif line.startswith('• ') or line.startswith('- ') or any(keyword in line for keyword in ['•', '•']):
                # 列表项
                clean_line = line.replace('• ', '').replace('- ', '')
                para.text = f'• {clean_line}'
                para.font.size = Pt(16)
                para.font.color.rgb = text_color
                para.left_indent = Inches(0.3)
                para.level = 1
            else:
                # 普通文本
                para.text = line
                para.font.size = Pt(16)
                para.font.color.rgb = text_color
                para.left_indent = Inches(0.1)
            
            para.font.name = '微软雅黑'
            para.space_after = Pt(8)
    
    # 4. 精美的小结页
    if 'summary' in content_sections:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        
        # 背景渐变效果
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(248, 249, 250)
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12.33), Inches(1))
        title_frame = title_box.text_frame
        title_para = title_frame.paragraphs[0]
        title_para.text = "小结"
        title_para.font.size = Pt(32)
        title_para.font.bold = True
        title_para.font.color.rgb = primary_color
        title_para.alignment = PP_ALIGN.LEFT
        title_para.font.name = '微软雅黑'
        
        # 添加背景形状
        bg_shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, 
            Inches(0.8), Inches(1.5), Inches(11.73), Inches(5.5)
        )
        bg_fill = bg_shape.fill
        bg_fill.solid()
        bg_fill.fore_color.rgb = RGBColor(255, 255, 255)
        
        line = bg_shape.line
        line.color.rgb = accent_color
        line.width = Pt(2)
        
        # 内容
        content_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.33), Inches(5.0))
        content_frame = content_box.text_frame
        content_frame.word_wrap = True
        content_frame.margin_left = Inches(0.3)
        content_frame.margin_right = Inches(0.3)
        
        summary_parts = content_sections['summary'].split('\n\n')
        for i, part in enumerate(summary_parts):
            if i > 0:
                content_frame.add_paragraph()
            
            if part.startswith('本节课重点回顾'):
                # 标题段落
                title_para = content_frame.paragraphs[-1] if i > 0 else content_frame.paragraphs[0]
                title_para.text = part
                title_para.font.size = Pt(18)
                title_para.font.bold = True
                title_para.font.color.rgb = secondary_color
                title_para.alignment = PP_ALIGN.LEFT
            elif part.startswith('课后思考'):
                # 另一个标题段落
                title_para = content_frame.add_paragraph()
                title_para.text = part.split('\n')[0]  # 取标题行
                title_para.font.size = Pt(18)
                title_para.font.bold = True
                title_para.font.color.rgb = accent_color
                title_para.alignment = PP_ALIGN.LEFT
                
                # 添加思考问题
                for j, line in enumerate(part.split('\n')[1:]):
                    if j > 0:
                        content_frame.add_paragraph()
                    
                    thought_para = content_frame.paragraphs[-1]
                    thought_para.text = line.strip('• ')
                    thought_para.font.size = Pt(16)
                    thought_para.font.color.rgb = text_color
                    thought_para.left_indent = Inches(0.3)
            else:
                # 正文段落
                para = content_frame.paragraphs[-1] if i > 0 else content_frame.paragraphs[0]
                para.text = part
                para.font.size = Pt(16)
                para.font.color.rgb = text_color
                para.alignment = PP_ALIGN.LEFT
            
            if not (part.startswith('本节课重点回顾') or part.startswith('课后思考')):
                para.font.name = '微软雅黑'
        
        # 添加装饰元素
        decoration = slide.shapes.add_shape(
            MSO_SHAPE.CHEVRON, 
            Inches(12.0), Inches(5.0), Inches(0.8), Inches(0.8)
        )
        deco_fill = decoration.fill
        deco_fill.solid()
        deco_fill.fore_color.rgb = accent_color
    
    # 保存演示文稿
    filename = f"第{lecture_number}节课_{lecture_title}_精美版.pptx"
    filepath = os.path.join(os.getcwd(), filename)
    prs.save(filepath)
    
    print(f"第{lecture_number}节课精美演示文稿已创建并保存至: {filepath}")
    return filepath

def create_beautiful_all_lectures():
    """创建所有20节课的精美PPT"""
    
    # 定义每节课的内容
    lectures = [
        {
            "number": 1,
            "title": "系统架构总览",
            "content": {
                "objectives": ("• 理解华又科技视频监控平台的整体架构\n"
                              "• 掌握模块化设计理念及其商业价值\n"
                              "• 了解五大核心模块的功能划分\n"
                              "• 学习系统架构的商业定位与市场策略"),
                "sections": [
                    {
                        "title": "系统架构概览",
                        "content": ("华又科技视频监控平台 (VSPlatform)\n\n"
                                   "整体架构分为5大核心模块:\n\n"
                                   "1. 华音-HYVoice - SIP信令网关系统\n"
                                   "2. 华流-HYStream - 流媒体转发服务器\n"
                                   "3. 华控-HYControl - 统一设备管控平台\n"
                                   "4. 华显-HYDisplay - 多媒体客户端组件\n"
                                   "5. 华传-HYTrans - 实时数据传输引擎\n\n"
                                   "设计理念：模块化、可独立销售、商业价值导向")
                    },
                    {
                        "title": "模块化设计理念",
                        "content": ("为什么采用模块化设计？\n\n"
                                   "• 独立开发与部署\n"
                                   "• 降低系统耦合度\n"
                                   "• 支持灵活组合销售\n"
                                   "• 便于维护与升级\n\n"
                                   "模块化优势:\n\n"
                                   "• 可独立销售的单元\n"
                                   "• 标准化接口\n"
                                   "• 降低客户成本\n"
                                   "• 提高市场适应性")
                    },
                    {
                        "title": "五大核心模块详解",
                        "content": ("华音-HYVoice (SIP信令网关)\n"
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
                    },
                    {
                        "title": "商业价值与市场定位",
                        "content": ("目标客户群体:\n\n"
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
                    },
                    {
                        "title": "技术架构亮点",
                        "content": ("核心技术优势:\n\n"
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
                    },
                    {
                        "title": "产品化与商业化",
                        "content": ("商业模式:\n\n"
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
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 华又科技视频监控平台采用模块化设计\n"
                           "• 五大核心模块各有独立功能与商业价值\n"
                           "• 技术架构优势明显，适合多种应用场景\n"
                           "• 商业模式灵活，适应不同客户需求\n\n"
                           
                           "课后思考:\n\n"
                           "• 模块化设计如何平衡灵活性与复杂性?\n"
                           "• 如何针对不同客户群体制定销售策略?")
            }
        },
        {
            "number": 2,
            "title": "核心模块拆分与设计思想",
            "content": {
                "objectives": ("• 理解核心模块拆分的原则和方法\n"
                              "• 掌握各模块的设计思想和职责划分\n"
                              "• 学习模块间的协作机制\n"
                              "• 了解模块化对商业价值的影响"),
                "sections": [
                    {
                        "title": "模块拆分原则",
                        "content": ("垂直拆分 vs 水平拆分\n\n"
                                   "垂直拆分（推荐）:\n"
                                   "• 按业务领域划分\n"
                                   "• 每个模块负责一个完整业务功能\n"
                                   "• 降低模块间耦合度\n\n"
                                   "水平拆分:\n"
                                   "• 按技术层次划分\n"
                                   "• 如表示层、业务逻辑层、数据访问层\n\n"
                                   "华又科技采用垂直拆分方式:\n"
                                   "• 华音：信令处理\n"
                                   "• 华流：媒体转发\n"
                                   "• 华控：设备管控\n"
                                   "• 华显：客户端展示\n"
                                   "• 华传：数据传输")
                    },
                    {
                        "title": "华音-HYVoice 模块设计",
                        "content": ("SIP信令网关系统设计思想\n\n"
                                   "职责:\n"
                                   "• 处理SIP协议信令\n"
                                   "• 管理设备注册与注销\n"
                                   "• 维护设备状态信息\n\n"
                                   "技术特点:\n"
                                   "• 基于libosip2开源库\n"
                                   "• 支持GB/T 28181标准\n"
                                   "• 高并发注册处理能力\n\n"
                                   "商业价值:\n"
                                   "• 统一设备接入\n"
                                   "• 协议兼容性强\n"
                                   "• 降低集成成本")
                    },
                    {
                        "title": "华流-HYStream 模块设计",
                        "content": ("流媒体转发服务器设计思想\n\n"
                                   "职责:\n"
                                   "• 视频流转发\n"
                                   "• 码流转换\n"
                                   "• 录像存储\n\n"
                                   "技术特点:\n"
                                   "• IOCP异步模型\n"
                                   "• 零拷贝技术\n"
                                   "• 流媒体复用\n\n"
                                   "商业价值:\n"
                                   "• 高并发支持\n"
                                   "• 低延迟传输\n"
                                   "• 节省带宽成本")
                    },
                    {
                        "title": "华控-HYControl 模块设计",
                        "content": ("统一设备管控平台设计思想\n\n"
                                   "职责:\n"
                                   "• 设备状态监控\n"
                                   "• 远程控制指令下发\n"
                                   "• 配置管理\n\n"
                                   "技术特点:\n"
                                   "• 多协议支持\n"
                                   "• 心跳检测机制\n"
                                   "• 断线自动重连\n\n"
                                   "商业价值:\n"
                                   "• 统一管控多品牌设备\n"
                                   "• 降低运维成本\n"
                                   "• 提高管理效率")
                    },
                    {
                        "title": "华显-HYDisplay 模块设计",
                        "content": ("多媒体客户端组件设计思想\n\n"
                                   "职责:\n"
                                   "• 视频播放\n"
                                   "• 电视墙显示\n"
                                   "• 报警联动\n\n"
                                   "技术特点:\n"
                                   "• DirectUI界面框架\n"
                                   "• 硬件加速解码\n"
                                   "• 自定义布局\n\n"
                                   "商业价值:\n"
                                   "• 界面友好\n"
                                   "• 多屏显示\n"
                                   "• 降低培训成本")
                    },
                    {
                        "title": "华传-HYTrans 模块设计",
                        "content": ("实时数据传输引擎设计思想\n\n"
                                   "职责:\n"
                                   "• 数据加密传输\n"
                                   "• 断线重连\n"
                                   "• 负载均衡\n\n"
                                   "技术特点:\n"
                                   "• 自定义安全协议\n"
                                   "• 智能路由\n"
                                   "• 网络自适应\n\n"
                                   "商业价值:\n"
                                   "• 高安全性\n"
                                   "• 稳定传输\n"
                                   "• 降低网络依赖")
                    },
                    {
                        "title": "模块协作机制",
                        "content": ("模块间通信方式\n\n"
                                   "API调用:\n"
                                   "• RESTful API\n"
                                   "• gRPC\n"
                                   "• 消息队列\n\n"
                                   "数据共享:\n"
                                   "• 统一配置中心\n"
                                   "• 共享数据库\n"
                                   "• 缓存系统\n\n"
                                   "事件驱动:\n"
                                   "• 消息中间件\n"
                                   "• 事件总线\n"
                                   "• 发布订阅模式")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 核心模块按垂直业务领域拆分\n"
                           "• 每个模块有明确职责和边界\n"
                           "• 模块间通过标准接口协作\n"
                           "• 模块化设计提升商业价值\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何确定模块的职责边界?\n"
                           "• 模块间耦合度如何控制?")
            }
        },
        {
            "number": 3,
            "title": "IOCP异步模型与零拷贝技术",
            "content": {
                "objectives": ("• 深入理解IOCP异步模型原理\n"
                              "• 掌握零拷贝技术的实现方法\n"
                              "• 学习高性能网络编程技术\n"
                              "• 了解这些技术在视频监控中的应用"),
                "sections": [
                    {
                        "title": "IOCP异步模型概述",
                        "content": ("IOCP (I/O Completion Port) 是Windows平台高效的异步I/O模型\n\n"
                                   "核心概念:\n"
                                   "• 完成端口：操作系统管理的队列\n"
                                   "• 工作线程：处理I/O完成通知\n"
                                   "• 重叠I/O：异步I/O操作\n\n"
                                   "优势:\n"
                                   "• 高并发处理能力\n"
                                   "• 线程池管理\n"
                                   "• 最小上下文切换开销\n"
                                   "• 避免线程竞争")
                    },
                    {
                        "title": "IOCP工作原理",
                        "content": ("IOCP工作机制:\n\n"
                                   "1. 创建完成端口\n"
                                   "2. 关联文件句柄到完成端口\n"
                                   "3. 创建工作者线程\n"
                                   "4. 工作者线程调用GetQueuedCompletionStatus等待I/O完成\n"
                                   "5. 发起异步I/O操作\n"
                                   "6. 操作完成后系统自动放入完成队列\n"
                                   "7. 工作者线程处理完成通知\n\n"
                                   "在华流-HYStream中的应用:\n"
                                   "• 高效处理大量并发连接\n"
                                   "• 优化视频流传输性能")
                    },
                    {
                        "title": "零拷贝技术原理",
                        "content": ("传统数据拷贝 vs 零拷贝\n\n"
                                   "传统方式:\n"
                                   "磁盘 → 内核缓冲区 → 用户缓冲区 → 网络缓冲区 → 网络\n\n"
                                   "零拷贝技术:\n"
                                   "• 直接内存访问(DMA)\n"
                                   "• sendfile()系统调用\n"
                                   "• mmap()内存映射\n"
                                   "• 避免不必要的内存拷贝\n\n"
                                   "在视频流传输中的应用:\n"
                                   "• 减少CPU开销\n"
                                   "• 提升传输效率\n"
                                   "• 降低延迟")
                    },
                    {
                        "title": "IOCP在视频监控中的实现",
                        "content": ("华流-HYStream中的IOCP实现:\n\n"
                                   "1. 为每个客户端连接创建重叠结构\n"
                                   "2. 使用WSARecv和WSASend进行异步网络操作\n"
                                   "3. 通过线程池处理大量并发视频流\n"
                                   "4. 实现高效的流媒体复用机制\n\n"
                                   "性能提升:\n"
                                   "• 支持数千个并发连接\n"
                                   "• 降低CPU使用率\n"
                                   "• 减少内存分配/释放开销")
                    },
                    {
                        "title": "零拷贝在视频流处理中的应用",
                        "content": ("在华流-HYStream中的零拷贝应用:\n\n"
                                   "1. 直接从视频源读取到网络发送\n"
                                   "2. 避免中间缓冲区拷贝\n"
                                   "3. 利用DirectShow/FFmpeg的内存共享机制\n\n"
                                   "效果:\n"
                                   "• 带宽利用率提升30%以上\n"
                                   "• CPU使用率降低40%\n"
                                   "• 支持更高并发数")
                    },
                    {
                        "title": "性能对比与测试",
                        "content": ("性能测试结果:\n\n"
                                   "传统模型 vs IOCP+零拷贝模型\n\n"
                                   "并发连接数:\n"
                                   "• 传统: 500连接时性能下降\n"
                                   "• IOCP: 轻松支持2000+连接\n\n"
                                   "CPU使用率:\n"
                                   "• 传统: 高负载下80-90%\n"
                                   "• IOCP+零拷贝: 高负载下30-40%\n\n"
                                   "延迟表现:\n"
                                   "• 传统: 1-2秒\n"
                                   "• IOCP+零拷贝: <500毫秒")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• IOCP是Windows平台高效的异步I/O模型\n"
                           "• 零拷贝技术可显著提升性能\n"
                           "• 在视频监控中应用效果显著\n"
                           "• 技术实现需考虑系统兼容性\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何在Linux平台实现类似效果?\n"
                           "• 零拷贝技术的局限性是什么?")
            }
        },
        {
            "number": 4,
            "title": "分布式架构与边缘计算适配",
            "content": {
                "objectives": ("• 理解分布式系统设计原则\n"
                              "• 掌握边缘计算架构设计\n"
                              "• 学习负载均衡与故障转移\n"
                              "• 了解微服务架构在视频监控中的应用"),
                "sections": [
                    {
                        "title": "分布式系统设计原则",
                        "content": ("分布式架构设计核心原则:\n\n"
                                   "1. 无状态设计\n"
                                   "  - 服务实例可以自由扩展\n"
                                   "  - 提高系统可用性\n\n"
                                   "2. 数据分区\n"
                                   "  - 按业务维度划分数据\n"
                                   "  - 实现水平扩展\n\n"
                                   "3. 最终一致性\n"
                                   "  - CAP定理权衡\n"
                                   "  - BASE理论应用\n\n"
                                   "4. 容错设计\n"
                                   "  - 熔断机制\n"
                                   "  - 降级策略")
                    },
                    {
                        "title": "边缘计算架构",
                        "content": ("边缘计算在视频监控中的应用:\n\n"
                                   "边缘节点部署:\n"
                                   "• 靠近数据源部署计算资源\n"
                                   "• 减少数据传输延迟\n"
                                   "• 降低网络带宽压力\n\n"
                                   "边缘处理能力:\n"
                                   "• 视频流预处理\n"
                                   "• 智能分析与筛选\n"
                                   "• 实时告警触发\n\n"
                                   "中心与边缘协同:\n"
                                   "• 边缘处理实时数据\n"
                                   "• 中心汇总与长期存储\n"
                                   "• 策略下发与配置同步")
                    },
                    {
                        "title": "负载均衡策略",
                        "content": ("负载均衡在分布式视频监控中的实现:\n\n"
                                   "客户端请求分发:\n"
                                   "• 一致性哈希算法\n"
                                   "• 轮询算法\n"
                                   "• 权重分配\n\n"
                                   "服务器负载评估:\n"
                                   "• CPU使用率\n"
                                   "• 内存使用情况\n"
                                   "• 网络带宽占用\n"
                                   "• 连接数\n\n"
                                   "华又科技的ConHash实现:\n"
                                   "• 虚拟节点技术\n"
                                   "• 动态权重调整\n"
                                   "• 故障节点自动剔除")
                    },
                    {
                        "title": "故障转移与容灾",
                        "content": ("高可用架构设计:\n\n"
                                   "服务冗余:\n"
                                   "• 多实例部署\n"
                                   "• 主备切换机制\n"
                                   "• 自动故障检测\n\n"
                                   "数据备份:\n"
                                   "• 实时数据同步\n"
                                   "• 定期快照备份\n"
                                   "• 跨地域容灾\n\n"
                                   "健康检查:\n"
                                   "• 心跳机制\n"
                                   "• 接口可用性检测\n"
                                   "• 业务逻辑检查")
                    },
                    {
                        "title": "微服务架构实现",
                        "content": ("华又科技微服务架构:\n\n"
                                   "服务拆分:\n"
                                   "• 华音-HYVoice: 信令服务\n"
                                   "• 华流-HYStream: 媒体服务\n"
                                   "• 华控-HYControl: 控制服务\n"
                                   "• 华显-HYDisplay: 展示服务\n"
                                   "• 华传-HYTrans: 传输服务\n\n"
                                   "服务治理:\n"
                                   "• 服务注册与发现\n"
                                   "• 配置中心\n"
                                   "• API网关\n"
                                   "• 监控与追踪")
                    },
                    {
                        "title": "容器化部署",
                        "content": ("Docker容器化部署:\n\n"
                                   "优势:\n"
                                   "• 环境一致性\n"
                                   "• 快速部署与扩展\n"
                                   "• 资源隔离\n\n"
                                   "Kubernetes编排:\n"
                                   "• 自动扩缩容\n"
                                   "• 服务发现\n"
                                   "• 滚动更新\n\n"
                                   "部署策略:\n"
                                   "• 蓝绿部署\n"
                                   "• 金丝雀发布\n"
                                   "• A/B测试")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 分布式架构提升系统扩展性\n"
                           "• 边缘计算优化实时处理能力\n"
                           "• 负载均衡保障系统性能\n"
                           "• 容错设计提高系统可靠性\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何设计合理的数据分片策略?\n"
                           "• 边缘节点如何保障数据安全?")
            }
        },
        {
            "number": 5,
            "title": "SIP协议栈与信令控制",
            "content": {
                "objectives": ("• 理解SIP协议的基本原理\n"
                              "• 掌握SIP消息处理机制\n"
                              "• 学习设备注册与状态管理\n"
                              "• 了解SIP在视频监控中的应用"),
                "sections": [
                    {
                        "title": "SIP协议基础",
                        "content": ("Session Initiation Protocol (SIP) 概述:\n\n"
                                   "SIP是一种应用层控制协议，用于创建、修改和终止多媒体会话。\n\n"
                                   "核心概念:\n"
                                   "• SIP URI: 标识用户或资源\n"
                                   "• SIP方法: INVITE, ACK, BYE, OPTIONS, REGISTER等\n"
                                   "• SIP头域: Call-ID, From, To, Via, CSeq等\n"
                                   "• SIP状态码: 1xx-6xx响应分类")
                    },
                    {
                        "title": "SIP消息结构",
                        "content": ("SIP请求消息格式:\n\n"
                                   "请求行:\n"
                                   "  METHOD sip:user@domain:port SIP/2.0\n\n"
                                   "头域:\n"
                                   "  Via: SIP/2.0/UDP client.domain.com;rport;branch=z9hG4bKnashds8\n"
                                   "  Max-Forwards: 70\n"
                                   "  From: \"Alice\" <sip:alice@atlanta.com>;tag=1928301774\n"
                                   "  To: \"Bob\" <sip:bob@biloxi.com>\n"
                                   "  Call-ID: a84b4c983423432@example.com\n"
                                   "  CSeq: 314159 INVITE\n"
                                   "  Contact: <sip:alice@client.example.com>\n\n"
                                   "消息体:\n"
                                   "  SDP(Session Description Protocol) 描述媒体参数")
                    },
                    {
                        "title": "设备注册流程",
                        "content": ("SIP设备注册过程:\n\n"
                                   "1. 设备发起REGISTER请求\n"
                                   "   - 包含认证信息\n"
                                   "   - 指定有效期\n\n"
                                   "2. 服务器响应401 Unauthorized\n"
                                   "   - 包含质询信息\n\n"
                                   "3. 设备重新发送REGISTER\n"
                                   "   - 携带认证凭据\n\n"
                                   "4. 服务器返回200 OK\n"
                                   "   - 确认注册成功\n\n"
                                   "华音-HYVoice实现:\n"
                                   "• 支持Digest认证\n"
                                   "• 支持GB/T 28181标准\n"
                                   "• 高并发注册处理")
                    },
                    {
                        "title": "信令控制机制",
                        "content": ("华音-HYVoice信令控制:\n\n"
                                   "呼叫控制:\n"
                                   "• INVITE: 建立会话\n"
                                   "• ACK: 确认响应\n"
                                   "• BYE: 结束会话\n"
                                   "• CANCEL: 取消请求\n\n"
                                   "状态管理:\n"
                                   "• 设备在线/离线状态\n"
                                   "• 会话状态跟踪\n"
                                   "• 保活机制\n\n"
                                   "错误处理:\n"
                                   "• 临时错误重试\n"
                                   "• 永久错误处理\n"
                                   "• 故障转移")
                    },
                    {
                        "title": "SIP与视频监控集成",
                        "content": ("SIP在视频监控中的应用:\n\n"
                                   "设备接入:\n"
                                   "• IPCam、DVR、NVR通过SIP接入\n"
                                   "• 支持GB/T 28181国标协议\n\n"
                                   "流控制:\n"
                                   "• INVITE请求建立视频流\n"
                                   "• SDP协商媒体参数\n\n"
                                   "PTZ控制:\n"
                                   "• 通过SIP MESSAGE发送控制命令\n"
                                   "• 支持预置位、巡航等功能")
                    },
                    {
                        "title": "libosip2库应用",
                        "content": ("华音-HYVoice使用libosip2:\n\n"
                                   "功能特点:\n"
                                   "• 完整的SIP协议栈实现\n"
                                   "• 消息解析与构建\n"
                                   "• 事务管理\n"
                                   "• 类型安全的API\n\n"
                                   "集成优势:\n"
                                   "• 成熟稳定\n"
                                   "• 轻量级\n"
                                   "• 易于嵌入\n\n"
                                   "定制化开发:\n"
                                   "• 扩展自定义头域\n"
                                   "• 自定义消息处理逻辑\n"
                                   "• 性能优化")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• SIP协议是多媒体会话控制标准\n"
                           "• 设备注册与信令控制是核心功能\n"
                           "• libosip2提供了可靠的协议实现\n"
                           "• 在视频监控中有广泛应用\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何优化SIP消息处理性能?\n"
                           "• 如何处理大规模设备注册?")
            }
        },
        {
            "number": 6,
            "title": "流媒体处理与转发",
            "content": {
                "objectives": ("• 理解流媒体协议与技术\n"
                              "• 掌握流媒体转发实现原理\n"
                              "• 学习视频编解码技术\n"
                              "• 了解流媒体在视频监控中的应用"),
                "sections": [
                    {
                        "title": "流媒体协议",
                        "content": ("主要流媒体协议:\n\n"
                                   "RTSP (Real Time Streaming Protocol):\n"
                                   "• 用于控制流媒体服务器\n"
                                   "• 支持播放、暂停、快进等操作\n"
                                   "• 基于RTP/RTCP传输\n\n"
                                   "RTP (Real-time Transport Protocol):\n"
                                   "• 实时数据传输\n"
                                   "• 提供时间戳和序列号\n\n"
                                   "RTCP (RTP Control Protocol):\n"
                                   "• 服务质量反馈\n"
                                   "• 传输统计信息\n\n"
                                   "其他协议:\n"
                                   "• RTMP (Real-Time Messaging Protocol)\n"
                                   "• HLS (HTTP Live Streaming)\n"
                                   "• WebRTC (Web Real-Time Communication)")
                    },
                    {
                        "title": "华流-HYStream架构",
                        "content": ("流媒体转发服务器架构:\n\n"
                                   "输入模块:\n"
                                   "• RTSP客户端，连接摄像头\n"
                                   "• 接收H.264/H.265视频流\n\n"
                                   "处理模块:\n"
                                   "• 解封装、转码\n"
                                   "• 码率自适应\n\n"
                                   "分发模块:\n"
                                   "• 流媒体复用\n"
                                   "• 多协议输出(RTSP/RTMP/HLS)\n\n"
                                   "管理模块:\n"
                                   "• 会话管理\n"
                                   "• 负载均衡\n"
                                   "• 统计监控")
                    },
                    {
                        "title": "流媒体复用技术",
                        "content": ("解决带宽浪费的核心技术:\n\n"
                                   "传统方式:\n"
                                   "• 每个客户端建立独立连接\n"
                                   "• 摄像头产生多个视频流\n"
                                   "• 带宽成倍增长\n\n"
                                   "流媒体复用:\n"
                                   "• 摄像头只需一个上行流\n"
                                   "• 服务器内部复制分发\n"
                                   "• 显著节省带宽\n\n"
                                   "实现机制:\n"
                                   "• 单点拉流，多点分发\n"
                                   "• 内存共享机制\n"
                                   "• 零拷贝技术应用")
                    },
                    {
                        "title": "视频编解码技术",
                        "content": ("主流视频编码标准:\n\n"
                                   "H.264/AVC:\n"
                                   "• 广泛应用，兼容性好\n"
                                   "• 高压缩比\n\n"
                                   "H.265/HEVC:\n"
                                   "• 压缩效率比H.264高50%\n"
                                   "• 适合4K/8K视频\n\n"
                                   "VP8/VP9:\n"
                                   "• Google开源编码\n"
                                   "• WebRTC常用\n\n"
                                   "FFmpeg集成:\n"
                                   "• 支持多种编码格式\n"
                                   "• 硬件加速支持\n"
                                   "• 实时转码能力")
                    },
                    {
                        "title": "流媒体转发实现",
                        "content": ("华流-HYStream核心实现:\n\n"
                                   "IOCP异步处理:\n"
                                   "• 高并发连接管理\n"
                                   "• 零拷贝数据传输\n\n"
                                   "流管理:\n"
                                   "• 流的创建、销毁\n"
                                   "• 客户端连接管理\n"
                                   "• 状态监控\n\n"
                                   "QoS保障:\n"
                                   "• 码率自适应\n"
                                   "• 丢包重传机制\n"
                                   "• 延迟优化")
                    },
                    {
                        "title": "性能优化策略",
                        "content": ("提升流媒体性能的方法:\n\n"
                                   "1. 连接复用\n"
                                   "  - 减少握手开销\n"
                                   "  - 提高资源利用率\n\n"
                                   "2. 内存池管理\n"
                                   "  - 减少内存分配/释放开销\n"
                                   "  - 防止内存碎片\n\n"
                                   "3. 缓冲策略\n"
                                   "  - 合理设置缓冲区大小\n"
                                   "  - 平滑网络抖动\n\n"
                                   "4. 负载均衡\n"
                                   "  - 分散处理压力\n"
                                   "  - 提高系统可用性")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 流媒体协议是视频传输基础\n"
                           "• 流媒体复用技术节省带宽\n"
                           "• FFmpeg提供强大编解码能力\n"
                           "• IOCP模型保障高性能\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何平衡视频质量和带宽?\n"
                           "• 如何处理网络不稳定情况?")
            }
        },
        {
            "number": 7,
            "title": "一致性哈希与负载均衡",
            "content": {
                "objectives": ("• 理解一致性哈希算法原理\n"
                              "• 掌握负载均衡策略\n"
                              "• 学习虚拟节点技术\n"
                              "• 了解在视频监控系统中的应用"),
                "sections": [
                    {
                        "title": "一致性哈希算法",
                        "content": ("传统哈希 vs 一致性哈希:\n\n"
                                   "传统哈希问题:\n"
                                   "• 使用hash(key) % N计算节点\n"
                                   "• 节点变化时大部分数据需重新分布\n\n"
                                   "一致性哈希优势:\n"
                                   "• 节点变化时仅需移动少量数据\n"
                                   "• 保持良好的负载均衡\n"
                                   "• 支持动态扩缩容\n\n"
                                   "核心思想:\n"
                                   "• 将节点和数据映射到环形哈希空间\n"
                                   "• 按顺时针方向查找最近的节点")
                    },
                    {
                        "title": "一致性哈希实现",
                        "content": ("哈希环构造:\n\n"
                                   "1. 将所有节点通过哈希函数映射到环上\n"
                                   "2. 数据通过相同哈希函数映射到环上\n"
                                   "3. 顺时针找到第一个大于等于数据哈希值的节点\n\n"
                                   "节点增删处理:\n"
                                   "• 新增节点: 仅影响其逆时针相邻节点的数据\n"
                                   "• 删除节点: 其数据由逆时针相邻节点接管\n\n"
                                   "华又科技ConHash实现:\n"
                                   "• 基于MD5哈希函数\n"
                                   "• 支持权重配置\n"
                                   "• 动态节点管理")
                    },
                    {
                        "title": "虚拟节点技术",
                        "content": ("虚拟节点解决的问题:\n\n"
                                   "物理节点不均匀分布:\n"
                                   "• 导致负载不均衡\n"
                                   "• 部分节点过载\n\n"
                                   "虚拟节点原理:\n"
                                   "• 每个物理节点对应多个虚拟节点\n"
                                   "• 虚拟节点在环上均匀分布\n"
                                   "• 实现更好的负载均衡\n\n"
                                   "权重实现:\n"
                                   "• 高性能节点分配更多虚拟节点\n"
                                   "• 低性能节点分配较少虚拟节点")
                    },
                    {
                        "title": "负载均衡策略",
                        "content": ("常见负载均衡算法:\n\n"
                                   "轮询(Round Robin):\n"
                                   "• 依次分配请求\n"
                                   "• 简单公平但不考虑负载\n\n"
                                   "加权轮询:\n"
                                   "• 按权重分配请求\n"
                                   "• 考虑节点性能差异\n\n"
                                   "最少连接:\n"
                                   "• 分配给连接数最少的节点\n"
                                   "• 动态适应负载变化\n\n"
                                   "一致性哈希:\n"
                                   "• 保持会话粘性\n"
                                   "• 减少节点变动影响")
                    },
                    {
                        "title": "在视频监控中的应用",
                        "content": ("华又科技系统中的负载均衡:\n\n"
                                   "流媒体分发:\n"
                                   "• 使用一致性哈希选择流媒体服务器\n"
                                   "• 保持相同视频源的请求路由到同一服务器\n\n"
                                   "设备接入:\n"
                                   "• 摄像头注册时分配SIP信令服务器\n"
                                   "• 保证信令处理的一致性\n\n"
                                   "存储分配:\n"
                                   "• 视频录像分发到存储节点\n"
                                   "• 保证数据局部性")
                    },
                    {
                        "title": "性能与优化",
                        "content": ("一致性哈希性能考量:\n\n"
                                   "平衡性(Balance):\n"
                                   "• 请求尽可能均匀分布\n"
                                   "• 虚拟节点改善平衡性\n\n"
                                   "单调性(Monotonicity):\n"
                                   "• 节点变化不影响已有映射\n"
                                   "• 仅需移动少量数据\n\n"
                                   "分散性(Scatter):\n"
                                   "• 不同副本分布在不同节点\n"
                                   "• 避免单点故障\n\n"
                                   "优化措施:\n"
                                   "• 适当增加虚拟节点数量\n"
                                   "• 监控负载分布情况\n"
                                   "• 动态调整节点权重")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 一致性哈希解决动态扩缩容问题\n"
                           "• 虚拟节点改善负载均衡\n"
                           "• 在视频监控系统中有广泛应用\n"
                           "• 需要权衡性能和复杂性\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何选择合适的虚拟节点数量?\n"
                           "• 如何处理热点数据问题?")
            }
        },
        {
            "number": 8,
            "title": "界面设计与DirectUI",
            "content": {
                "objectives": ("• 理解DirectUI界面框架\n"
                              "• 掌握界面设计原则\n"
                              "• 学习XML界面定义\n"
                              "• 了解在视频监控客户端的应用"),
                "sections": [
                    {
                        "title": "DirectUI框架概述",
                        "content": ("DirectUI (Direct User Interface) 特点:\n\n"
                                   "传统界面框架问题:\n"
                                   "• 依赖系统窗口句柄\n"
                                   "• 皮肤定制困难\n"
                                   "• 绘制效率低下\n\n"
                                   "DirectUI优势:\n"
                                   "• 无需系统窗口句柄\n"
                                   "• 完全自定义绘制\n"
                                   "• 高性能渲染\n"
                                   "• 灵活的皮肤机制\n\n"
                                   "DuiLib_Ultimate:\n"
                                   "• 开源DirectUI库\n"
                                   "• 支持丰富的控件类型\n"
                                   "• XML界面定义")
                    },
                    {
                        "title": "DuiLib架构设计",
                        "content": ("核心组件:\n\n"
                                   "控件系统:\n"
                                   "• WindowImplBase: 窗口基类\n"
                                   "• Control: 所有控件基类\n"
                                   "• Label, Button, Edit等具体控件\n\n"
                                   "布局系统:\n"
                                   "• HorizontalLayout, VerticalLayout\n"
                                   "• TileLayout, TabLayout\n"
                                   "• 自定义布局器\n\n"
                                   "绘制系统:\n"
                                   "• Render引擎\n"
                                   "• GDI/GDI+绘制\n"
                                   "• 双缓冲技术")
                    },
                    {
                        "title": "XML界面定义",
                        "content": ("界面定义示例:\n\n"
                                   "<Window size=\"800,600\" caption=\"0,0,0,32\" \n"
                                   "        mininfo=\"600,480\" roundcorner=\"4,4\">\n"
                                   "  <VerticalLayout>\n"
                                   "    <HorizontalLayout height=\"60\">\n"
                                   "      <Label text=\"视频监控系统\" font=\"6\" />\n"
                                   "    </HorizontalLayout>\n"
                                   "    <TabLayout height=\"40\">\n"
                                   "      <Button text=\"实时预览\" name=\"btn_preview\" />\n"
                                   "      <Button text=\"录像回放\" name=\"btn_playback\" />\n"
                                   "    </TabLayout>\n"
                                   "    <Control />\n"
                                   "  </VerticalLayout>\n"
                                   "</Window>\n\n"
                                   "优点:\n"
                                   "• 界面与逻辑分离\n"
                                   "• 易于修改和维护\n"
                                   "• 支持动态加载")
                    },
                    {
                        "title": "华显-HYDisplay界面设计",
                        "content": ("视频监控客户端界面设计:\n\n"
                                   "主界面布局:\n"
                                   "• 顶部导航栏\n"
                                   "• 左侧设备树\n"
                                   "• 中央视频显示区\n"
                                   "• 底部状态栏\n\n"
                                   "视频显示控件:\n"
                                   "• 支持1x1, 2x2, 3x3, 4x4等布局\n"
                                   "• 拖拽调整布局\n"
                                   "• 双击全屏显示\n\n"
                                   "交互设计:\n"
                                   "• PTZ控制面板\n"
                                   "• 电子地图\n"
                                   "• 报警信息展示")
                    },
                    {
                        "title": "性能优化策略",
                        "content": ("界面性能优化:\n\n"
                                   "渲染优化:\n"
                                   "• 双缓冲减少闪烁\n"
                                   "• 脏矩形更新\n"
                                   "• GPU加速绘制\n\n"
                                   "内存管理:\n"
                                   "• 图片资源缓存\n"
                                   "• 控件对象池\n"
                                   "• 内存泄漏检测\n\n"
                                   "响应速度:\n"
                                   "• 异步加载界面\n"
                                   "• 预加载常用资源\n"
                                   "• UI线程与业务线程分离")
                    },
                    {
                        "title": "自定义控件开发",
                        "content": ("扩展DuiLib控件:\n\n"
                                   "视频播放控件:\n"
                                   "• 继承Control基类\n"
                                   "• 实现视频渲染逻辑\n"
                                   "• 处理鼠标键盘事件\n\n"
                                   "设备树控件:\n"
                                   "• 支持多级树形结构\n"
                                   "• 自定义节点图标\n"
                                   "• 拖拽排序功能\n\n"
                                   "开发步骤:\n"
                                   "• 继承合适的基类\n"
                                   "• 重写绘制方法\n"
                                   "• 处理消息事件\n"
                                   "• 注册到控件工厂")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• DirectUI提供灵活界面定制能力\n"
                           "• XML定义界面提升开发效率\n"
                           "• 在视频监控客户端应用广泛\n"
                           "• 需关注性能优化\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何实现现代化界面风格?\n"
                           "• 如何处理高DPI屏幕适配?")
            }
        },
        {
            "number": 9,
            "title": "电视墙控制系统",
            "content": {
                "objectives": ("• 理解电视墙系统架构\n"
                       "• 掌握多屏显示技术\n"
                       "• 学习布局管理机制\n"
                       "• 了解解码设备控制方法"),
                "sections": [
                    {
                        "title": "电视墙系统概述",
                        "content": ("电视墙系统在视频监控中的作用:\n\n"
                                   "大屏展示:\n"
                                   "• 多路视频同时显示\n"
                                   "• 重要事件突出显示\n"
                                   "• 应急指挥决策支持\n\n"
                                   "系统组成:\n"
                                   "• 显示单元(液晶拼接屏、LED屏)\n"
                                   "• 拼接处理器\n"
                                   "• 解码设备\n"
                                   "• 控制软件\n\n"
                                   "华又科技TVWallSystem:\n"
                                   "• 支持多种显示模式\n"
                                   "• 灵活布局配置\n"
                                   "• 高可靠性设计")
                    },
                    {
                        "title": "多屏显示技术",
                        "content": ("多屏显示实现原理:\n\n"
                                   "视频分割:\n"
                                   "• 将单路视频分割到多个屏幕\n"
                                   "• 保持视频原始比例\n\n"
                                   "布局管理:\n"
                                   "• 预设布局模板\n"
                                   "• 自定义布局配置\n"
                                   "• 布局热切换\n\n"
                                   "同步技术:\n"
                                   "• 帧同步\n"
                                   "• 时钟同步\n"
                                   "• 防止撕裂现象")
                    },
                    {
                        "title": "布局管理机制",
                        "content": ("布局管理核心功能:\n\n"
                                   "预设布局:\n"
                                   "• 1x1, 2x2, 3x3, 4x4等标准布局\n"
                                   "• 画中画模式\n"
                                   "• 拼接大屏模式\n\n"
                                   "自定义布局:\n"
                                   "• 拖拽调整窗口\n"
                                   "• 窗口大小调节\n"
                                   "• 层级管理\n\n"
                                   "布局保存与调用:\n"
                                   "• 方案模板管理\n"
                                   "• 快捷键调用\n"
                                   "• 自动恢复上次布局")
                    },
                    {
                        "title": "解码设备控制",
                        "content": ("解码设备管理:\n\n"
                                   "设备接入:\n"
                                   "• 自动发现解码设备\n"
                                   "• 设备状态监控\n"
                                   "• 故障自动切换\n\n"
                                   "码流分发:\n"
                                   "• 按需分配解码资源\n"
                                   "• 码流质量自适应\n"
                                   "• 带宽优化\n\n"
                                   "控制协议:\n"
                                   "• 私有控制协议\n"
                                   "• 标准ONVIF协议\n"
                                   "• 厂商定制协议")
                    },
                    {
                        "title": "华又科技TVWallSystem",
                        "content": ("系统架构设计:\n\n"
                                   "客户端层:\n"
                                   "• 界面展示\n"
                                   "• 用户交互\n"
                                   "• 布局控制\n\n"
                                   "服务层:\n"
                                   "• 布局管理\n"
                                   "• 设备控制\n"
                                   "• 码流调度\n\n"
                                   "设备层:\n"
                                   "• 解码设备\n"
                                   "• 显示设备\n"
                                   "• 网络设备")
                    },
                    {
                        "title": "性能优化与可靠性",
                        "content": ("系统性能优化:\n\n"
                                   "解码优化:\n"
                                   "• 硬件解码加速\n"
                                   "• 多线程并行处理\n"
                                   "• 内存复用技术\n\n"
                                   "显示优化:\n"
                                   "• GPU加速渲染\n"
                                   "• 帧率优化\n"
                                   "• 防抖动技术\n\n"
                                   "可靠性保障:\n"
                                   "• 双机热备\n"
                                   "• 故障自动切换\n"
                                   "• 日志监控告警")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 电视墙系统提升监控效率\n"
                           "• 多屏显示技术复杂但重要\n"
                           "• 布局管理增强实用性\n"
                           "• 解码设备控制是核心技术\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何实现4K/8K视频显示?\n"
                           "• 如何优化大规模电视墙系统?")
            }
        },
        {
            "number": 10,
            "title": "网络通信协议栈",
            "content": {
                "objectives": ("• 理解自定义网络协议\n"
                              "• 掌握VSMNetSDK设计原理\n"
                              "• 学习协议安全性设计\n"
                              "• 了解在视频监控中的应用"),
                "sections": [
                    {
                        "title": "VSMNetSDK概述",
                        "content": ("视频监控专用网络协议栈:\n\n"
                                   "设计目标:\n"
                                   "• 高效传输视频数据\n"
                                   "• 低延迟通信\n"
                                   "• 高可靠性保障\n\n"
                                   "协议特点:\n"
                                   "• 专为视频监控优化\n"
                                   "• 支持多种传输模式\n"
                                   "• 内建安全机制\n\n"
                                   "与标准协议区别:\n"
                                   "• 针对监控场景优化\n"
                                   "• 更高的传输效率\n"
                                   "• 更好的错误恢复")
                    },
                    {
                        "title": "协议栈架构",
                        "content": ("VSMNetSDK协议栈结构:\n\n"
                                   "应用层:\n"
                                   "• 设备控制命令\n"
                                   "• 视频流数据\n"
                                   "• 状态信息\n\n"
                                   "传输层:\n"
                                   "• TCP/UDP混合传输\n"
                                   "• 数据包重组\n"
                                   "• 重传机制\n\n"
                                   "网络层:\n"
                                   "• IP寻址\n"
                                   "• 路由选择\n\n"
                                   "安全层:\n"
                                   "• 数据加密\n"
                                   "• 身份认证\n"
                                   "• 完整性校验")
                    },
                    {
                        "title": "数据包结构设计",
                        "content": ("协议包格式:\n\n"
                                   "包头(固定32字节):\n"
                                   "• 魔数(4字节): 0x56534D4E ('VSMN')\n"
                                   "• 版本号(2字节): 协议版本\n"
                                   "• 包类型(2字节): 命令/数据/心跳\n"
                                   "• 序列号(4字节): 用于确认和重传\n"
                                   "• 数据长度(4字节): 后续数据长度\n"
                                   "• 校验和(4字节): CRC32校验\n"
                                   "• 预留(12字节): 未来扩展\n\n"
                                   "数据部分:\n"
                                   "• 根据包类型变化\n"
                                   "• 可变长度")
                    },
                    {
                        "title": "连接管理机制",
                        "content": ("连接建立与维护:\n\n"
                                   "握手协议:\n"
                                   "• 客户端发送认证请求\n"
                                   "• 服务器验证身份\n"
                                   "• 建立加密通道\n\n"
                                   "心跳机制:\n"
                                   "• 定期发送心跳包\n"
                                   "• 检测连接状态\n"
                                   "• 自动重连机制\n\n"
                                   "会话管理:\n"
                                   "• 会话状态跟踪\n"
                                   "• 超时清理\n"
                                   "• 资源回收")
                    },
                    {
                        "title": "安全机制设计",
                        "content": ("网络安全保障:\n\n"
                                   "身份认证:\n"
                                   "• 设备证书认证\n"
                                   "• 动态令牌机制\n"
                                   "• 防重放攻击\n\n"
                                   "数据加密:\n"
                                   "• AES-256加密\n"
                                   "• RSA密钥交换\n"
                                   "• 前向安全\n\n"
                                   "完整性校验:\n"
                                   "• HMAC-SHA256\n"
                                   "• 防篡改检测\n"
                                   "• 传输校验")
                    },
                    {
                        "title": "性能优化",
                        "content": ("协议性能优化:\n\n"
                                   "传输优化:\n"
                                   "• 批量发送减少网络开销\n"
                                   "• 压缩算法减小数据量\n"
                                   "• 选择性重传减少带宽消耗\n\n"
                                   "处理优化:\n"
                                   "• 异步处理提高并发\n"
                                   "• 内存池减少分配开销\n"
                                   "• 零拷贝技术\n\n"
                                   "网络适应:\n"
                                   "• 自适应码率\n"
                                   "• 拥塞控制\n"
                                   "• 丢包恢复")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• VSMNetSDK是专用协议栈\n"
                           "• 分层架构设计合理\n"
                           "• 安全机制保障传输\n"
                           "• 性能优化至关重要\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何设计更高效的压缩算法?\n"
                           "• 如何处理极端网络环境?")
            }
        },
        {
            "number": 11,
            "title": "数据处理与存储",
            "content": {
                "objectives": ("• 理解数据处理流程\n"
                              "• 掌握存储策略设计\n"
                              "• 学习TinyXML应用\n"
                              "• 了解日志系统设计"),
                "sections": [
                    {
                        "title": "数据处理流程",
                        "content": ("视频监控数据处理:\n\n"
                                   "数据采集:\n"
                                   "• 从摄像头获取视频流\n"
                                   "• 接收传感器数据\n"
                                   "• 收集设备状态信息\n\n"
                                   "数据预处理:\n"
                                   "• 格式标准化\n"
                                   "• 数据清洗\n"
                                   "• 异常值检测\n\n"
                                   "数据存储:\n"
                                   "• 实时数据缓存\n"
                                   "• 历史数据归档\n"
                                   "• 索引构建")
                    },
                    {
                        "title": "存储策略设计",
                        "content": ("分级存储策略:\n\n"
                                   "热数据:\n"
                                   "• 最近24小时视频\n"
                                   "• 高频访问数据\n"
                                   "• 存储在SSD\n\n"
                                   "温数据:\n"
                                   "• 1-7天历史数据\n"
                                   "• 中等访问频率\n"
                                   "• 存储在高速磁盘\n\n"
                                   "冷数据:\n"
                                   "• 超过7天的历史数据\n"
                                   "• 低频访问\n"
                                   "• 存储在大容量磁盘或云端")
                    },
                    {
                        "title": "TinyXML应用",
                        "content": ("配置文件管理:\n\n"
                                   "配置结构:\n"
                                   "• 服务器配置\n"
                                   "• 设备配置\n"
                                   "• 用户权限配置\n\n"
                                   "XML格式示例:\n"
                                   "<config>\n"
                                   "  <server ip=\"192.168.1.100\" port=\"554\" />\n"
                                   "  <storage path=\"D:\\video\" max_size=\"1024\" />\n"
                                   "  <network bandwidth_limit=\"100\" />\n"
                                   "</config>\n\n"
                                   "优势:\n"
                                   "• 人类可读\n"
                                   "• 结构化存储\n"
                                   "• 易于修改")
                    },
                    {
                        "title": "数据库设计",
                        "content": ("监控系统数据库设计:\n\n"
                                   "设备表:\n"
                                   "• 设备ID、名称、型号\n"
                                   "• IP地址、端口、用户名密码\n"
                                   "• 状态、在线时间\n\n"
                                   "录像表:\n"
                                   "• 录像ID、设备ID\n"
                                   "• 开始时间、结束时间\n"
                                   "• 文件路径、大小\n\n"
                                   "用户表:\n"
                                   "• 用户ID、姓名、角色\n"
                                   "• 权限列表、登录信息")
                    },
                    {
                        "title": "日志系统设计",
                        "content": ("完善的日志系统:\n\n"
                                   "日志级别:\n"
                                   "• DEBUG: 详细调试信息\n"
                                   "• INFO: 一般操作信息\n"
                                   "• WARN: 警告信息\n"
                                   "• ERROR: 错误信息\n"
                                   "• FATAL: 严重错误\n\n"
                                   "日志格式:\n"
                                   "• 时间戳\n"
                                   "• 级别\n"
                                   "• 线程ID\n"
                                   "• 模块名\n"
                                   "• 具体信息")
                    },
                    {
                        "title": "性能优化",
                        "content": ("数据处理性能优化:\n\n"
                                   "批量操作:\n"
                                   "• 批量插入数据库\n"
                                   "• 批量文件操作\n"
                                   "• 减少I/O次数\n\n"
                                   "索引优化:\n"
                                   "• 合理创建索引\n"
                                   "• 定期重建索引\n"
                                   "• 避免过度索引\n\n"
                                   "缓存机制:\n"
                                   "• 热点数据缓存\n"
                                   "• 查询结果缓存\n"
                                   "• 减少数据库访问")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 数据处理是系统核心\n"
                           "• 存储策略影响性能\n"
                           "• TinyXML管理配置\n"
                           "• 日志系统便于维护\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何设计大数据量的索引?\n"
                           "• 如何保障数据安全与隐私?")
            }
        },
        {
            "number": 12,
            "title": "图像处理与渲染",
            "content": {
                "objectives": ("• 理解图像处理技术\n"
                              "• 掌握CxImage库应用\n"
                              "• 学习渲染优化方法\n"
                              "• 了解图像分析算法"),
                "sections": [
                    {
                        "title": "图像处理基础",
                        "content": ("数字图像处理概念:\n\n"
                                   "像素与色彩:\n"
                                   "• RGB色彩模型\n"
                                   "• YUV色彩空间\n"
                                   "• 位深度与透明度\n\n"
                                   "图像格式:\n"
                                   "• JPEG: 有损压缩\n"
                                   "• PNG: 无损压缩\n"
                                   "• BMP: 未压缩\n"
                                   "• GIF: 动画支持\n\n"
                                   "基本操作:\n"
                                   "• 缩放、旋转、裁剪\n"
                                   "• 亮度、对比度调整\n"
                                   "• 色彩空间转换")
                    },
                    {
                        "title": "CxImage库应用",
                        "content": ("CxImage图像处理库:\n\n"
                                   "功能特点:\n"
                                   "• 支持多种图像格式\n"
                                   "• 图像变换操作\n"
                                   "• 色彩空间转换\n"
                                   "• 图像压缩\n\n"
                                   "在视频监控中的应用:\n"
                                   "• 截图功能\n"
                                   "• 图像预处理\n"
                                   "• 格式转换\n"
                                   "• 水印添加\n\n"
                                   "集成优势:\n"
                                   "• 轻量级\n"
                                   "• 易于集成\n"
                                   "• 功能丰富")
                    },
                    {
                        "title": "视频渲染优化",
                        "content": ("高效视频渲染技术:\n\n"
                                   "硬件加速:\n"
                                   "• DirectX视频输出\n"
                                   "• OpenGL渲染\n"
                                   "• GPU解码\n\n"
                                   "多线程渲染:\n"
                                   "• 解码线程\n"
                                   "• 渲染线程\n"
                                   "• GUI线程分离\n\n"
                                   "内存优化:\n"
                                   "• 视频帧复用\n"
                                   "• 零拷贝传输\n"
                                   "• 智能缓存")
                    },
                    {
                        "title": "图像分析算法",
                        "content": ("基础图像分析:\n\n"
                                   "运动检测:\n"
                                   "• 背景减除法\n"
                                   "• 光流法\n"
                                   "• 帧差法\n\n"
                                   "图像增强:\n"
                                   "• 直方图均衡化\n"
                                   "• 锐化滤波\n"
                                   "• 噪声去除\n\n"
                                   "特征提取:\n"
                                   "• 边缘检测\n"
                                   "• 角点检测\n"
                                   "• 形状识别")
                    },
                    {
                        "title": "实时处理技术",
                        "content": ("实时图像处理:\n\n"
                                   "流水线处理:\n"
                                   "• 输入 -> 解码 -> 处理 -> 渲染 -> 显示\n"
                                   "• 各阶段并行执行\n\n"
                                   "性能优化:\n"
                                   "• 算法复杂度控制\n"
                                   "• SIMD指令优化\n"
                                   "• 多核并行处理\n\n"
                                   "延迟控制:\n"
                                   "• 最小化处理管道\n"
                                   "• 预测性处理\n"
                                   "• 智能丢帧")
                    },
                    {
                        "title": "图像质量保障",
                        "content": ("保证图像质量的方法:\n\n"
                                   "编码质量:\n"
                                   "• 选择合适码率\n"
                                   "• 调整GOP结构\n"
                                   "• I帧间隔优化\n\n"
                                   "传输质量:\n"
                                   "• 网络自适应\n"
                                   "• 重传机制\n"
                                   "• 码率控制\n\n"
                                   "显示质量:\n"
                                   "• 去隔行扫描\n"
                                   "• 色彩校正\n"
                                   "• 锐度增强")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 图像处理是视频监控基础\n"
                           "• CxImage提供强大功能\n"
                           "• 渲染优化提升体验\n"
                           "• 实时处理是挑战\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何实现实时AI分析?\n"
                           "• 如何处理低光照图像?")
            }
        },
        {
            "number": 13,
            "title": "开发环境搭建与编译",
            "content": {
                "objectives": ("• 掌握开发环境配置\n"
                              "• 学习依赖库管理\n"
                              "• 了解编译构建流程\n"
                              "• 掌握调试技巧"),
                "sections": [
                    {
                        "title": "开发环境配置",
                        "content": ("Windows开发环境:\n\n"
                                   "编译器:\n"
                                   "• Visual Studio 2019/2022\n"
                                   "• 支持C++17标准\n\n"
                                   "版本控制:\n"
                                   "• Git for Windows\n"
                                   "• 支持分支管理\n\n"
                                   "构建工具:\n"
                                   "• CMake 3.15+\n"
                                   "• 支持多平台构建\n\n"
                                   "依赖管理:\n"
                                   "• vcpkg\n"
                                   "• Conan\n"
                                   "• 手动管理")
                    },
                    {
                        "title": "依赖库管理",
                        "content": ("华又科技系统依赖库:\n\n"
                                   "核心库:\n"
                                   "• boost: 提供各种实用工具\n"
                                   "• ffmpeg: 音视频编解码\n"
                                   "• libosip2: SIP协议栈\n\n"
                                   "GUI库:\n"
                                   "• DuiLib_Ultimate: 界面框架\n\n"
                                   "网络库:\n"
                                   "• WinSock2: Windows网络编程\n\n"
                                   "图像库:\n"
                                   "• CxImage: 图像处理\n\n"
                                   "XML处理:\n"
                                   "• TinyXML: 配置文件解析")
                    },
                    {
                        "title": "CMake构建系统",
                        "content": ("CMakeLists.txt示例:\n\n"
                                   "cmake_minimum_required(VERSION 3.15)\n"
                                   "project(HYVoice VERSION 1.0)\n\n"
                                   "set(CMAKE_CXX_STANDARD 17)\n"
                                   "set(CMAKE_CXX_STANDARD_REQUIRED ON)\n\n"
                                   "# 查找依赖库\n"
                                   "find_package(Boost REQUIRED COMPONENTS system thread)\n"
                                   "find_package(PkgConfig REQUIRED)\n\n"
                                   "# 包含头文件目录\n"
                                   "include_directories(${PROJECT_SOURCE_DIR}/include)\n\n"
                                   "# 定义可执行文件\n"
                                   "add_executable(hyvoice main.cpp)\n\n"
                                   "# 链接库\n"
                                   "target_link_libraries(hyvoice ${Boost_LIBRARIES})")
                    },
                    {
                        "title": "编译构建流程",
                        "content": ("标准构建流程:\n\n"
                                   "1. 获取源码:\n"
                                   "   git clone <repository>\n\n"
                                   "2. 创建构建目录:\n"
                                   "   mkdir build && cd build\n\n"
                                   "3. 配置项目:\n"
                                   "   cmake .. -G \"Visual Studio 16 2019\" -A x64\n\n"
                                   "4. 构建项目:\n"
                                   "   cmake --build . --config Release\n\n"
                                   "5. 安装(可选):\n"
                                   "   cmake --install . --prefix install_dir")
                    },
                    {
                        "title": "调试技巧",
                        "content": ("高效调试方法:\n\n"
                                   "静态分析:\n"
                                   "• 编译器警告\n"
                                   "• 静态分析工具\n"
                                   "• 代码审查\n\n"
                                   "动态调试:\n"
                                   "• VS调试器\n"
                                   "• 内存检测工具\n"
                                   "• 性能分析器\n\n"
                                   "日志调试:\n"
                                   "• 结构化日志\n"
                                   "• 分级日志\n"
                                   "• 异步日志")
                    },
                    {
                        "title": "持续集成",
                        "content": ("CI/CD实践:\n\n"
                                   "构建服务器:\n"
                                   "• Jenkins\n"
                                   "• GitHub Actions\n"
                                   "• Azure DevOps\n\n"
                                   "自动化测试:\n"
                                   "• 单元测试\n"
                                   "• 集成测试\n"
                                   "• 性能测试\n\n"
                                   "部署策略:\n"
                                   "• 蓝绿部署\n"
                                   "• 金丝雀发布\n"
                                   "• 滚动更新")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 合理的开发环境提升效率\n"
                           "• 依赖库管理至关重要\n"
                           "• CMake简化构建过程\n"
                           "• 调试技巧不可或缺\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何自动化构建流程?\n"
                           "• 如何保障构建环境一致性?")
            }
        },
        {
            "number": 14,
            "title": "多线程编程与并发控制",
            "content": {
                "objectives": ("• 理解多线程编程原理\n"
                              "• 掌握并发控制技术\n"
                              "• 学习锁机制应用\n"
                              "• 了解线程安全设计"),
                "sections": [
                    {
                        "title": "多线程基础",
                        "content": ("Windows多线程编程:\n\n"
                                   "线程创建:\n"
                                   "• std::thread\n"
                                   "• CreateThread API\n\n"
                                   "线程管理:\n"
                                   "• 线程池\n"
                                   "• 工作队列\n"
                                   "• 任务调度\n\n"
                                   "线程同步:\n"
                                   "• 互斥锁\n"
                                   "• 信号量\n"
                                   "• 事件对象")
                    },
                    {
                        "title": "线程安全设计",
                        "content": ("保障线程安全的方法:\n\n"
                                   "数据隔离:\n"
                                   "• 线程局部存储\n"
                                   "• 无共享数据设计\n\n"
                                   "同步机制:\n"
                                   "• 互斥锁保护临界区\n"
                                   "• 读写锁优化性能\n"
                                   "• 原子操作\n\n"
                                   "避免死锁:\n"
                                   "• 锁顺序\n"
                                   "• 超时机制\n"
                                   "• 死锁检测")
                    },
                    {
                        "title": "锁机制应用",
                        "content": ("不同场景的锁选择:\n\n"
                                   "互斥锁(std::mutex):\n"
                                   "• 保护共享资源\n"
                                   "• 独占访问\n\n"
                                   "读写锁:\n"
                                   "• 读多写少场景\n"
                                   "• 提高并发性能\n\n"
                                   "自旋锁:\n"
                                   "• 短暂临界区\n"
                                   "• 避免线程切换\n\n"
                                   "原子操作:\n"
                                   "• 简单变量操作\n"
                                   "• 无锁编程基础")
                    },
                    {
                        "title": "华又科技系统中的应用",
                        "content": ("各模块的多线程应用:\n\n"
                                   "华音-HYVoice:\n"
                                   "• 每个设备连接一个线程\n"
                                   "• SIP消息处理线程池\n\n"
                                   "华流-HYStream:\n"
                                   "• IOCP工作线程\n"
                                   "• 视频解码线程\n"
                                   "• 网络发送线程\n\n"
                                   "华控-HYControl:\n"
                                   "• 设备状态监控线程\n"
                                   "• 心跳检测线程\n\n"
                                   "华显-HYDisplay:\n"
                                   "• GUI主线程\n"
                                   "• 视频渲染线程\n"
                                   "• 网络接收线程")
                    },
                    {
                        "title": "性能优化",
                        "content": ("多线程性能优化:\n\n"
                                   "减少锁竞争:\n"
                                   "• 细化锁粒度\n"
                                   "• 减少临界区大小\n"
                                   "• 无锁数据结构\n\n"
                                   "负载均衡:\n"
                                   "• 工作窃取算法\n"
                                   "• 动态任务分配\n\n"
                                   "内存访问优化:\n"
                                   "• 避免伪共享\n"
                                   "• 线程绑定CPU核心\n"
                                   "• NUMA感知分配")
                    },
                    {
                        "title": "调试与测试",
                        "content": ("并发程序调试:\n\n"
                                   "竞态条件检测:\n"
                                   "• 静态分析工具\n"
                                   "• 动态检测工具\n"
                                   "• TSAN检测器\n\n"
                                   "压力测试:\n"
                                   "• 多线程并发测试\n"
                                   "• 长时间运行测试\n\n"
                                   "性能分析:\n"
                                   "• 线程剖析器\n"
                                   "• 锁竞争分析\n"
                                   "• 上下文切换统计")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 多线程提升系统性能\n"
                           "• 线程安全至关重要\n"
                           "• 合理选择同步机制\n"
                           "• 性能优化是持续工作\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何设计无锁数据结构?\n"
                           "• 如何评估线程模型性能?")
            }
        },
        {
            "number": 15,
            "title": "性能优化策略",
            "content": {
                "objectives": ("• 掌握性能分析方法\n"
                              "• 学习优化策略\n"
                              "• 了解内存管理优化\n"
                              "• 学习网络传输优化"),
                "sections": [
                    {
                        "title": "性能分析方法",
                        "content": ("性能分析工具与技术:\n\n"
                                   "CPU分析:\n"
                                   "• Visual Studio性能探查器\n"
                                   "• Intel VTune\n"
                                   "• Windows性能计数器\n\n"
                                   "内存分析:\n"
                                   "• Application Verifier\n"
                                   "• Valgrind\n"
                                   "• 内存镜像分析\n\n"
                                   "网络分析:\n"
                                   "• Wireshark抓包\n"
                                   "• NetLimiter流量监控\n"
                                   "• 带宽利用率统计")
                    },
                    {
                        "title": "CPU优化策略",
                        "content": ("提升CPU效率:\n\n"
                                   "算法优化:\n"
                                   "• 选择合适的数据结构\n"
                                   "• 优化时间复杂度\n"
                                   "• 减少不必要的计算\n\n"
                                   "代码优化:\n"
                                   "• 减少函数调用开销\n"
                                   "• 循环展开\n"
                                   "• 缓存友好访问模式\n\n"
                                   "并行计算:\n"
                                   "• 多线程并行\n"
                                   "• SIMD指令\n"
                                   "• GPU加速")
                    },
                    {
                        "title": "内存管理优化",
                        "content": ("内存使用优化:\n\n"
                                   "内存池技术:\n"
                                   "• 预分配内存块\n"
                                   "• 减少分配/释放开销\n"
                                   "• 防止内存碎片\n\n"
                                   "对象复用:\n"
                                   "• 对象池\n"
                                   "• 连接池\n"
                                   "• 缓冲区复用\n\n"
                                   "内存布局:\n"
                                   "• 数据对齐\n"
                                   "• 热数据聚集\n"
                                   "• 避免虚假共享")
                    },
                    {
                        "title": "网络传输优化",
                        "content": ("网络性能提升:\n\n"
                                   "协议优化:\n"
                                   "• 减少协议头开销\n"
                                   "• 批量传输\n"
                                   "• 压缩算法\n\n"
                                   "带宽利用:\n"
                                   "• 码率自适应\n"
                                   "• 拥塞控制\n"
                                   "• QoS保障\n\n"
                                   "延迟优化:\n"
                                   "• 预连接\n"
                                   "• 连接复用\n"
                                   "• 边缘节点部署")
                    },
                    {
                        "title": "IO性能优化",
                        "content": ("IO效率提升:\n\n"
                                   "异步IO:\n"
                                   "• IOCP模型\n"
                                   "• 零拷贝技术\n"
                                   "• 重叠IO操作\n\n"
                                   "批量操作:\n"
                                   "• 批量数据库操作\n"
                                   "• 批量文件操作\n"
                                   "• 减少系统调用\n\n"
                                   "缓存策略:\n"
                                   "• 热数据缓存\n"
                                   "• 预读取\n"
                                   "• 写合并")
                    },
                    {
                        "title": "华又科技优化实践",
                        "content": ("在系统中的优化实践:\n\n"
                                   "华流-HYStream:\n"
                                   "• 流媒体复用节省带宽\n"
                                   "• IOCP提升并发能力\n"
                                   "• 零拷贝减少CPU开销\n\n"
                                   "华音-HYVoice:\n"
                                   "• 连接池管理SIP连接\n"
                                   "• 批量消息处理\n\n"
                                   "华控-HYControl:\n"
                                   "• 心跳合并减少网络开销\n"
                                   "• 设备状态缓存")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 性能分析是优化前提\n"
                           "• 多层面优化策略\n"
                           "• 内存管理至关重要\n"
                           "• 网络优化提升体验\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何平衡性能与稳定性?\n"
                           "• 如何量化优化效果?")
            }
        },
        {
            "number": 16,
            "title": "调试与测试方法",
            "content": {
                "objectives": ("• 掌握调试技巧\n"
                              "• 学习测试方法\n"
                              "• 了解自动化测试\n"
                              "• 学习质量保障流程"),
                "sections": [
                    {
                        "title": "调试技巧",
                        "content": ("高效调试方法:\n\n"
                                   "静态调试:\n"
                                   "• 编译器警告设置\n"
                                   "• 静态代码分析\n"
                                   "• 代码审查\n\n"
                                   "动态调试:\n"
                                   "• IDE调试器\n"
                                   "• 条件断点\n"
                                   "• 内存监视\n\n"
                                   "日志调试:\n"
                                   "• 结构化日志\n"
                                   "• 分级日志记录\n"
                                   "• 性能日志")
                    },
                    {
                        "title": "单元测试",
                        "content": ("单元测试实践:\n\n"
                                   "测试框架:\n"
                                   "• Google Test\n"
                                   "• Boost.Test\n"
                                   "• Catch2\n\n"
                                   "测试原则:\n"
                                   "• 单一职责\n"
                                   "• 可重复执行\n"
                                   "• 快速执行\n\n"
                                   "Mock技术:\n"
                                   "• 模拟外部依赖\n"
                                   "• Google Mock\n"
                                   "• 测试隔离")
                    },
                    {
                        "title": "集成测试",
                        "content": ("模块间集成测试:\n\n"
                                   "接口测试:\n"
                                   "• API功能验证\n"
                                   "• 数据格式检查\n"
                                   "• 错误处理测试\n\n"
                                   "系统测试:\n"
                                   "• 端到端功能验证\n"
                                   "• 性能基准测试\n"
                                   "• 压力测试\n\n"
                                   "场景测试:\n"
                                   "• 业务流程验证\n"
                                   "• 异常情况处理\n"
                                   "• 恢复能力测试")
                    },
                    {
                        "title": "自动化测试",
                        "content": ("测试自动化实现:\n\n"
                                   "持续集成:\n"
                                   "• Jenkins流水线\n"
                                   "• GitHub Actions\n"
                                   "• 自动构建测试\n\n"
                                   "测试脚本:\n"
                                   "• Python测试脚本\n"
                                   "• 自动化UI测试\n"
                                   "• 性能回归测试\n\n"
                                   "测试报告:\n"
                                   "• 覆盖率报告\n"
                                   "• 性能对比\n"
                                   "• 缺陷统计")
                    },
                    {
                        "title": "性能测试",
                        "content": ("性能评估方法:\n\n"
                                   "负载测试:\n"
                                   "• 模拟真实用户行为\n"
                                   "• 渐进式增加负载\n"
                                   "• 监控系统指标\n\n"
                                   "压力测试:\n"
                                   "• 超出设计负载\n"
                                   "• 系统极限测试\n"
                                   "• 稳定性验证\n\n"
                                   "基准测试:\n"
                                   "• 标准化测试场景\n"
                                   "• 性能对比\n"
                                   "• 优化验证")
                    },
                    {
                        "title": "质量保障流程",
                        "content": ("完整的质量保障:\n\n"
                                   "开发阶段:\n"
                                   "• 代码规范\n"
                                   "• 代码审查\n"
                                   "• 单元测试\n\n"
                                   "测试阶段:\n"
                                   "• 功能测试\n"
                                   "• 集成测试\n"
                                   "• 系统测试\n\n"
                                   "发布阶段:\n"
                                   "• 部署验证\n"
                                   "• 监控告警\n"
                                   "• 回滚预案")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 调试是开发必备技能\n"
                           "• 测试保障软件质量\n"
                           "• 自动化提升效率\n"
                           "• 质量流程制度化\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何设计有效的测试用例?\n"
                           "• 如何平衡测试覆盖率与成本?")
            }
        },
        {
            "number": 17,
            "title": "部署与运维",
            "content": {
                "objectives": ("• 掌握系统部署方案\n"
                              "• 学习监控告警机制\n"
                              "• 了解故障处理流程\n"
                              "• 学习运维自动化"),
                "sections": [
                    {
                        "title": "部署方案",
                        "content": ("多种部署模式:\n\n"
                                   "单机部署:\n"
                                   "• 适用于小型系统\n"
                                   "• 快速部署验证\n"
                                   "• 资源整合度高\n\n"
                                   "集群部署:\n"
                                   "• 高可用架构\n"
                                   "• 负载均衡\n"
                                   "• 故障转移\n\n"
                                   "容器化部署:\n"
                                   "• Docker容器\n"
                                   "• Kubernetes编排\n"
                                   "• 微服务架构")
                    },
                    {
                        "title": "监控系统",
                        "content": ("全方位监控体系:\n\n"
                                   "系统监控:\n"
                                   "• CPU、内存、磁盘使用率\n"
                                   "• 网络带宽、连接数\n"
                                   "• 进程状态\n\n"
                                   "应用监控:\n"
                                   "• 服务可用性\n"
                                   "• 响应时间\n"
                                   "• 错误率\n\n"
                                   "业务监控:\n"
                                   "• 视频流数量\n"
                                   "• 设备在线率\n"
                                   "• 存储使用情况")
                    },
                    {
                        "title": "告警机制",
                        "content": ("智能告警系统:\n\n"
                                   "告警级别:\n"
                                   "• 紧急: 系统不可用\n"
                                   "• 重要: 功能受影响\n"
                                   "• 警告: 潜在问题\n\n"
                                   "告警方式:\n"
                                   "• 邮件通知\n"
                                   "• 短信提醒\n"
                                   "• IM推送\n\n"
                                   "告警抑制:\n"
                                   "• 避免告警风暴\n"
                                   "• 相关性分析\n"
                                   "• 自愈机制")
                    },
                    {
                        "title": "故障处理",
                        "content": ("故障处理流程:\n\n"
                                   "故障检测:\n"
                                   "• 自动监控发现\n"
                                   "• 智能分析根因\n"
                                   "• 快速定位问题\n\n"
                                   "应急响应:\n"
                                   "• 故障升级机制\n"
                                   "• 预案自动执行\n"
                                   "• 人工介入处理\n\n"
                                   "恢复验证:\n"
                                   "• 功能验证\n"
                                   "• 性能验证\n"
                                   "• 数据完整性检查")
                    },
                    {
                        "title": "运维自动化",
                        "content": ("自动化运维实践:\n\n"
                                   "部署自动化:\n"
                                   "• CI/CD流水线\n"
                                   "• 蓝绿部署\n"
                                   "• 金丝雀发布\n\n"
                                   "配置管理:\n"
                                   "• 配置中心\n"
                                   "• 配置变更审计\n"
                                   "• 灰度发布\n\n"
                                   "运维脚本:\n"
                                   "• 日常巡检\n"
                                   "• 数据备份\n"
                                   "• 日志清理")
                    },
                    {
                        "title": "性能调优",
                        "content": ("持续性能优化:\n\n"
                                   "性能基线:\n"
                                   "• 建立性能标准\n"
                                   "• 定期对比分析\n"
                                   "• 性能趋势跟踪\n\n"
                                   "容量规划:\n"
                                   "• 资源使用预测\n"
                                   "• 扩容规划\n"
                                   "• 成本优化\n\n"
                                   "优化实践:\n"
                                   "• 瓶颈识别\n"
                                   "• 专项优化\n"
                                   "• 效果验证")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 部署方案需考虑场景\n"
                           "• 监控告警及时响应\n"
                           "• 故障处理流程化\n"
                           "• 运维自动化提效\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何设计高可用架构?\n"
                           "• 如何保障数据安全?")
            }
        },
        {
            "number": 18,
            "title": "产品模块化与商业化",
            "content": {
                "objectives": ("• 理解模块化设计价值\n"
                              "• 学习商业化策略\n"
                              "• 掌握许可计费系统\n"
                              "• 了解客户定制方法"),
                "sections": [
                    {
                        "title": "模块化设计价值",
                        "content": ("模块化带来的商业价值:\n\n"
                                   "开发价值:\n"
                                   "• 独立开发、测试、部署\n"
                                   "• 降低系统复杂度\n"
                                   "• 提高开发效率\n\n"
                                   "商业价值:\n"
                                   "• 按需采购模块\n"
                                   "• 灵活组合方案\n"
                                   "• 降低客户成本\n\n"
                                   "华又科技实践:\n"
                                   "• 五大独立模块\n"
                                   "• 标准化接口\n"
                                   "• 可插拔架构")
                    },
                    {
                        "title": "商业化策略",
                        "content": ("多元化商业模式:\n\n"
                                   "模块化销售:\n"
                                   "• 单模块独立销售\n"
                                   "• 模块组合套餐\n"
                                   "• 按功能收费\n\n"
                                   "订阅服务:\n"
                                   "• SaaS模式\n"
                                   "• 按使用量计费\n"
                                   "• 持续技术支持\n\n"
                                   "定制开发:\n"
                                   "• 个性化需求\n"
                                   "• 专属解决方案\n"
                                   "• 长期合作")
                    },
                    {
                        "title": "许可计费系统",
                        "content": ("完善的许可管理:\n\n"
                                   "许可类型:\n"
                                   "• 开发版: 有限功能\n"
                                   "• 试用版: 时间限制\n"
                                   "• 商业版: 全功能\n"
                                   "• 企业版: 定制功能\n\n"
                                   "计费模式:\n"
                                   "• 按设备数量\n"
                                   "• 按并发连接\n"
                                   "• 按存储容量\n"
                                   "• 按功能模块")
                    },
                    {
                        "title": "客户定制方法",
                        "content": ("满足个性化需求:\n\n"
                                   "界面定制:\n"
                                   "• Logo替换\n"
                                   "• 颜色主题\n"
                                   "• 界面布局\n\n"
                                   "功能定制:\n"
                                   "• 工作流程\n"
                                   "• 业务规则\n"
                                   "• 集成接口\n\n"
                                   "部署定制:\n"
                                   "• 硬件适配\n"
                                   "• 网络环境\n"
                                   "• 安全要求")
                    },
                    {
                        "title": "市场定位",
                        "content": ("精准市场定位:\n\n"
                                   "目标客户:\n"
                                   "• 电信运营商\n"
                                   "• 安防集成商\n"
                                   "• 智慧城市\n"
                                   "• 云服务商\n\n"
                                   "竞争优势:\n"
                                   "• 技术领先\n"
                                   "• 模块化设计\n"
                                   "• 高性价比\n"
                                   "• 本土化服务")
                    },
                    {
                        "title": "产品管理",
                        "content": ("产品生命周期管理:\n\n"
                                   "版本规划:\n"
                                   "• 功能路线图\n"
                                   "• 技术演进\n"
                                   "• 市场反馈\n\n"
                                   "质量管理:\n"
                                   "• 质量标准\n"
                                   "• 测试验证\n"
                                   "• 持续改进\n\n"
                                   "客户服务:\n"
                                   "• 技术支持\n"
                                   "• 培训服务\n"
                                   "• 咨询服务")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 模块化设计创造价值\n"
                           "• 商业化策略多元化\n"
                           "• 许可系统保障收益\n"
                           "• 定制服务满足需求\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何平衡标准化与定制化?\n"
                           "• 如何制定合理定价策略?")
            }
        },
        {
            "number": 19,
            "title": "国际化与本地化",
            "content": {
                "objectives": ("• 掌握多语言支持技术\n"
                              "• 学习本地化适配方法\n"
                              "• 了解法规合规要求\n"
                              "• 学习全球化运营策略"),
                "sections": [
                    {
                        "title": "多语言支持",
                        "content": ("国际化架构设计:\n\n"
                                   "资源管理:\n"
                                   "• 字符串资源外置\n"
                                   "• 资源文件管理\n"
                                   "• 动态切换语言\n\n"
                                   "编码支持:\n"
                                   "• Unicode编码\n"
                                   "• UTF-8存储\n"
                                   "• 字体适配\n\n"
                                   "布局适配:\n"
                                   "• RTL语言支持\n"
                                   "• 文本长度变化\n"
                                   "• 界面自适应")
                    },
                    {
                        "title": "本地化适配",
                        "content": ("区域特性适配:\n\n"
                                   "时间日期:\n"
                                   "• 时区处理\n"
                                   "• 日期格式\n"
                                   "• 本地节日\n\n"
                                   "数字格式:\n"
                                   "• 数字分隔符\n"
                                   "• 货币符号\n"
                                   "• 百分比格式\n\n"
                                   "文化适配:\n"
                                   "• 颜色含义\n"
                                   "• 符号意义\n"
                                   "• 习俗禁忌")
                    },
                    {
                        "title": "法规合规",
                        "content": ("数据保护法规:\n\n"
                                   "GDPR (欧盟):\n"
                                   "• 数据主体权利\n"
                                   "• 数据传输限制\n"
                                   "• 违规处罚\n\n"
                                   "CCPA (加州):\n"
                                   "• 消费者权利\n"
                                   "• 数据披露要求\n\n"
                                   "PIPL (中国):\n"
                                   "• 个人信息保护\n"
                                   "• 跨境传输审批\n\n"
                                   "合规实现:\n"
                                   "• 数据加密\n"
                                   "• 访问控制\n"
                                   "• 审计日志")
                    },
                    {
                        "title": "全球化部署",
                        "content": ("全球服务架构:\n\n"
                                   "CDN部署:\n"
                                   "• 本地化节点\n"
                                   "• 内容缓存\n"
                                   "• 加速访问\n\n"
                                   "数据中心:\n"
                                   "• 多区域部署\n"
                                   "• 数据本地化\n"
                                   "• 合规要求\n\n"
                                   "网络优化:\n"
                                   "• 智能DNS\n"
                                   "• 路由优化\n"
                                   "• 延迟最小化")
                    },
                    {
                        "title": "本地化运营",
                        "content": ("本地化运营策略:\n\n"
                                   "技术支持:\n"
                                   "• 本地化团队\n"
                                   "• 语言支持\n"
                                   "• 时区覆盖\n\n"
                                   "市场推广:\n"
                                   "• 本地化营销\n"
                                   "• 合作伙伴\n"
                                   "• 渠道建设\n\n"
                                   "客户服务:\n"
                                   "• 本地化服务\n"
                                   "• 文化适配\n"
                                   "• 定制化方案")
                    },
                    {
                        "title": "技术实现",
                        "content": ("国际化技术实现:\n\n"
                                   "框架支持:\n"
                                   "• ICU库\n"
                                   "• Boost.Locale\n"
                                   "• 自研框架\n\n"
                                   "资源管理:\n"
                                   "• JSON格式\n"
                                   "• PO文件\n"
                                   "• 数据库存储\n\n"
                                   "自动化流程:\n"
                                   "• 翻译管理\n"
                                   "• 质量检查\n"
                                   "• 持续集成")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 多语言支持技术基础\n"
                           "• 本地化适配关键点\n"
                           "• 法规合规必不可少\n"
                           "• 全球化运营策略\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何平衡全球化与本地化?\n"
                           "• 如何处理多法规冲突?")
            }
        },
        {
            "number": 20,
            "title": "未来发展与技术演进",
            "content": {
                "objectives": ("• 了解技术发展趋势\n"
                              "• 学习AI集成方法\n"
                              "• 掌握云原生技术\n"
                              "• 了解5G与边缘计算"),
                "sections": [
                    {
                        "title": "技术发展趋势",
                        "content": ("视频监控技术演进方向:\n\n"
                                   "智能化:\n"
                                   "• AI算法集成\n"
                                   "• 智能分析\n"
                                   "• 自动预警\n\n"
                                   "云化:\n"
                                   "• 云原生架构\n"
                                   "• 微服务化\n"
                                   "• 弹性伸缩\n\n"
                                   "边缘化:\n"
                                   "• 边缘计算\n"
                                   "• 本地处理\n"
                                   "• 低延迟响应")
                    },
                    {
                        "title": "AI集成技术",
                        "content": ("人工智能在视频监控中的应用:\n\n"
                                   "目标检测:\n"
                                   "• YOLO算法\n"
                                   "• SSD算法\n"
                                   "• 实时检测\n\n"
                                   "人脸识别:\n"
                                   "• 特征提取\n"
                                   "• 人脸比对\n"
                                   "• 黑名单预警\n\n"
                                   "行为分析:\n"
                                   "• 异常行为识别\n"
                                   "• 轨迹分析\n"
                                   "• 群体行为检测")
                    },
                    {
                        "title": "云原生技术",
                        "content": ("云原生架构实践:\n\n"
                                   "容器化:\n"
                                   "• Docker封装\n"
                                   "• 镜像管理\n"
                                   "• 资源隔离\n\n"
                                   "微服务:\n"
                                   "• 服务拆分\n"
                                   "• API网关\n"
                                   "• 服务治理\n\n"
                                   "编排:\n"
                                   "• Kubernetes\n"
                                   "• 服务发现\n"
                                   "• 自动扩缩容")
                    },
                    {
                        "title": "5G与边缘计算",
                        "content": ("新一代网络技术应用:\n\n"
                                   "5G特性:\n"
                                   "• 超低延迟(<1ms)\n"
                                   "• 大带宽(10Gbps)\n"
                                   "• 大连接(1M/km²)\n\n"
                                   "边缘计算:\n"
                                   "• 本地数据处理\n"
                                   "• 减少云端传输\n"
                                   "• 实时响应\n\n"
                                   "应用场景:\n"
                                   "• VR/AR监控\n"
                                   "• 无人机巡检\n"
                                   "• 车联网监控")
                    },
                    {
                        "title": "技术演进路线",
                        "content": ("华又科技技术路线图:\n\n"
                                   "近期(1-2年):\n"
                                   "• AI算法集成\n"
                                   "• 云原生改造\n"
                                   "• 5G适配\n\n"
                                   "中期(3-5年):\n"
                                   "• 全面边缘化\n"
                                   "• 自主学习\n"
                                   "• 预测性维护\n\n"
                                   "远期(5年以上):\n"
                                   "• 全息监控\n"
                                   "• 量子加密\n"
                                   "• 感知融合")
                    },
                    {
                        "title": "商业模式创新",
                        "content": ("新商业模式探索:\n\n"
                                   "数据服务:\n"
                                   "• 数据洞察\n"
                                   "• 趋势分析\n"
                                   "• 决策支持\n\n"
                                   "平台化:\n"
                                   "• 开放API\n"
                                   "• 生态建设\n"
                                   "• 应用市场\n\n"
                                   "即服务模式:\n"
                                   "• 监控即服务\n"
                                   "• AI即服务\n"
                                   "• 安全即服务")
                    }
                ],
                "summary": ("本节课重点回顾:\n\n"
                           "• 技术发展日新月异\n"
                           "• AI集成是必然趋势\n"
                           "• 云原生架构重要\n"
                           "• 5G边缘计算前景广阔\n\n"
                           
                           "课后思考:\n\n"
                           "• 如何平衡创新与稳定?\n"
                           "• 如何构建技术壁垒?")
            }
        }
    ]
    
    # 为每节课创建精美的PPT
    for lecture in lectures:
        create_beautiful_lecture_presentation(
            lecture_number=lecture["number"],
            lecture_title=lecture["title"],
            content_sections=lecture["content"]
        )

if __name__ == "__main__":
    create_beautiful_all_lectures()