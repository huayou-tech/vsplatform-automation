#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VSPlatform 代码资产拆分器
========================
把整套视频监控平台源码拆成多个独立 Git 仓库骨架，用于售卖。

功能：
  1. 按模块清单从原项目复制「源码文件」（自动排除编译产物/二进制）
  2. 每个仓库生成：README.md（卖点骨架） + LICENSE-SOURCE.txt + .gitignore
  3. 输出到 ../VSPlatform-Repos/<repo名>/，不破坏原工程

用法：
  python split_repos.py            # 预览（不复制）
  python split_repos.py --do       # 实际执行
"""
import os
import shutil
import argparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # VSPlatform/
OUT_ROOT = os.path.join(os.path.dirname(ROOT), "VSPlatform-Repos")

# 复制时跳过的目录 / 扩展名（编译产物、二进制、第三方大库）
SKIP_DIRS = {"Debug", "Release", "x64", "x86", "ipch", ".vs", ".git",
             ".svn", "bin", "lib", "obj", "temp_github_upload", "__pycache__"}
SKIP_EXT = {".obj", ".tlog", ".pdb", ".iobj", ".ipdb", ".ilk", ".exp",
            ".map", ".lib", ".dll", ".exe", ".ocx", ".sys", ".rar", ".zip",
            ".7z", ".gz", ".bz2", ".xz", ".sdf", ".suo", ".VC.db", ".ncb",
            ".opt", ".user", ".idb", ".aps", ".res", ".pyc"}

# ---------------------------------------------------------------------------
# 模块清单：repo名 -> (源目录, 一行卖点, 价格档位, 依赖说明)
# 价格档位: FREE(引流) / PAID(付费) / PREMIUM(高溢价)
# ---------------------------------------------------------------------------
MODULES = [
    # ---- 免费引流层 ----
    ("vsplatform", (".", "华又科技视频监控平台 · 总索引与架构文档（免费引流主仓）", "FREE",
        "本仓为导航，付费模块见各子仓")),
    ("common-libs", ("Common", "公共基础库：线程池/内存池/conhash/tinyxml/CxImage/DuiLib/boost/live555/ffmpeg", "FREE",
        "其他 SDK 仓的 third_party 依赖")),
    ("hyclog", ("HYCLog", "跨平台 C 日志库组件（轻量、线程安全）", "FREE",
        "可独立使用")),
    ("vsplatform-automation", (".", "Python 自动发布 & 内容爬虫系统（CSDN/多平台），引流工具", "FREE",
        "Python3 + requests + schedule")),

    # ---- 付费 SDK 层 ----
    ("vsnetsdk", ("VSNetSDK", "设备接入 SDK：登录/实时预览/云台/回放 标准 C API（含 39 个 HTML 接口文档）", "PAID",
        "依赖 common-libs/network4app")),
    ("vsplaysdk", ("VSPlaySDK", "音视频播放解码 SDK：渲染/播放控制封装", "PAID",
        "依赖 common-libs")),
    ("vsmnetsdk", ("VSMNetSDK", "媒体资源管理/转发 SDK", "PAID",
        "依赖 common-libs")),
    ("hyvideocapsdk", ("HYVideoCapSDK", "视频采集/编码封装 SDK（含 IDL 接口定义，支持 COM/ActiveX）", "PAID",
        "依赖 common-libs")),
    ("hyrtservice", ("HYRTService", "RTSP 实时流转发服务（高并发流转发网关）", "PAID",
        "依赖 common-libs")),
    ("rtspclientsdk", ("RTSPClientSDK", "RTSP 客户端拉流/播放 SDK（live555 风格）", "PAID",
        "依赖 common-libs")),
    ("hydisplay", ("HYDisplay_多媒体客户端", "多媒体客户端：主客户端 + OCX 网页控件（可浏览器嵌入演示）", "PAID",
        "依赖 VSNetSDK/VSPlaySDK")),
    ("hycmservice", ("HYCMService", "中心管理服务：设备管控调度核心（含 VQDService/VSPCMService 子模块）", "PAID",
        "依赖 common-libs")),
    ("hymmservice", ("HYMMService", "媒体管理服务：媒体存储/管理", "PAID",
        "依赖 common-libs")),
    ("tvwallsystem", ("TVWallSystem", "电视墙系统：多屏拼接上墙控制", "PAID",
        "依赖 VSPlaySDK")),
    ("hyregisterlib", ("HYRegisterLib", "软件授权注册库：机器码+MD5+注册码机制（可单独用于任何软件加密）", "PAID",
        "独立组件；另含 HYRegisterLib4Decoder")),

    # ---- 高溢价层 ----
    ("hysipserver", ("HYSipServer", "SIP / GB28181 国标接入服务：SIP 信令 + RTP + PS 封装（打通国内安防最大门槛）", "PREMIUM",
        "含 jrtplib/jthread；依赖 libosip2(在 common-libs)")),
    ("vqdservice", ("HYCMService/VQDService", "视频质量诊断服务：编码/传输/播放三维诊断（FFmpeg+OpenCV，<100ms/100+路并发）", "PREMIUM",
        "依赖 FFmpeg/OpenCV")),
    ("vspcmservice", ("HYCMService/VSPCMService", "设备管控核心服务：IOCP 高并发 + 线程池 + 内存池 + SOAP/WebService", "PREMIUM",
        "依赖 common-libs")),
    ("vsplatform-learning", ("LEARNING_MATERIALS", "学习资料包：系统架构/核心概念/实战/习题（配合视频课溢价）", "PREMIUM",
        "Markdown 文档")),
]

README_TPL = """# {title}

> 版权所有 © 华又科技 (Huayou Technology) | 状态：{tier_cn}

## 📦 模块简介
{desc}

## 💡 核心卖点
- 经过十年生产环境验证的企业级代码
- 文档/示例齐全，开箱即用
- 专业技术支持（购买后）

## 🔧 依赖
{dep}

## 🚀 编译 / 使用
1. 使用 Visual Studio 2017 或更高版本打开对应 `.sln`
2. 选择 Debug / Release 配置并生成解决方案
3. 详见各子目录说明

## 💰 授权与购买
本代码**不是开源软件**，受《源代码授权协议》(LICENSE-SOURCE.txt) 保护：
- ❌ 禁止公开上传、转售、再分发
- ✅ 购买后可用于一个商业项目
- 企业授权 / 培训授权请联系：**tech@huayoutech.com**
- 微信公众号：**华又科技**

## 📄 许可证
见 [LICENSE-SOURCE.txt](LICENSE-SOURCE.txt) —— 自定义源码授权协议，非 MIT。
"""


def copy_module(src_rel, dst):
    """复制源码文件，跳过编译产物与二进制。"""
    src = os.path.join(ROOT, src_rel)
    if not os.path.isdir(src):
        print(f"  [跳过] 源目录不存在: {src_rel}")
        return 0
    cnt = 0
    for dirpath, dirnames, filenames in os.walk(src):
        # 过滤目录
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        # 处理 vsplatform 主仓特殊：只拷文档与脚本
        for f in filenames:
            ext = os.path.splitext(f)[1].lower()
            if ext in SKIP_EXT:
                continue
            full = os.path.join(dirpath, f)
            rel = os.path.relpath(full, src)
            target = os.path.join(dst, rel)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            shutil.copy2(full, target)
            cnt += 1
    return cnt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--do", action="store_true", help="实际执行复制（否则仅预览）")
    args = ap.parse_args()

    print(f"源根目录 : {ROOT}")
    print(f"输出目录 : {OUT_ROOT}")
    print(f"模式     : {'执行' if args.do else '预览'}\n")

    for repo, (src_rel, desc, tier, dep) in MODULES:
        tier_cn = {"FREE": "免费引流", "PAID": "付费模块", "PREMIUM": "高溢价模块"}[tier]
        dst = os.path.join(OUT_ROOT, repo)
        if args.do:
            os.makedirs(dst, exist_ok=True)
            # 复制源码（主仓 vsplatform 只拷文档/脚本类）
            if repo == "vsplatform":
                # 只拷根目录的 .md / .py / .json(已脱敏) / .ps1
                n = 0
                for f in os.listdir(ROOT):
                    if f.lower().endswith((".md", ".py", ".ps1")) and not f.startswith("temp_"):
                        shutil.copy2(os.path.join(ROOT, f), os.path.join(dst, f))
                        n += 1
                # 拷贝学习资料进主仓做索引
                if os.path.isdir(os.path.join(ROOT, "LEARNING_MATERIALS")):
                    shutil.copytree(os.path.join(ROOT, "LEARNING_MATERIALS"),
                                    os.path.join(dst, "LEARNING_MATERIALS"), dirs_exist_ok=True)
                print(f"  [主仓] {repo}: 拷贝 {n} 个文档/脚本")
            elif repo == "vsplatform-automation":
                n = copy_module(".", dst)
                # 只保留 .py 与 .md
                for dp, dns, fns in os.walk(dst):
                    dns[:] = [d for d in dns if d not in SKIP_DIRS]
                    for f in fns:
                        if not f.endswith((".py", ".md", ".json", ".txt")):
                            p = os.path.join(dp, f)
                            try:
                                os.chmod(p, 0o777)
                                os.remove(p)
                            except PermissionError:
                                pass
                print(f"  [自动化] {repo}: 处理完成")
            else:
                n = copy_module(src_rel, dst)
                print(f"  [模块] {repo}: 拷贝 {n} 个文件 <- {src_rel}")

            # 生成 README
            title = repo
            with open(os.path.join(dst, "README.md"), "w", encoding="utf-8") as fh:
                fh.write(README_TPL.format(title=title, tier_cn=tier_cn, desc=desc, dep=dep))
            # LICENSE + .gitignore
            shutil.copy2(os.path.join(ROOT, "SELLKIT", "LICENSE-SOURCE.txt"),
                         os.path.join(dst, "LICENSE-SOURCE.txt"))
            shutil.copy2(os.path.join(ROOT, "SELLKIT", "gitignore_template.txt"),
                         os.path.join(dst, ".gitignore"))
        else:
            print(f"  [预览] {repo:24s} <- {src_rel:32s} ({tier_cn})")

    print("\n完成。" if args.do else "\n预览结束。加 --do 实际执行。")


if __name__ == "__main__":
    main()
