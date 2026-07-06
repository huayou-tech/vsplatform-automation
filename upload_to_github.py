#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub自动上传脚本
用于将CSDN文章和源码自动上传到GitHub仓库
"""

import os
import sys
import subprocess
import json
from datetime import datetime
import argparse

class GitHubUploader:
    def __init__(self, repo_path, github_token=None, repo_url=None):
        self.repo_path = repo_path
        self.github_token = github_token
        self.repo_url = repo_url
        self.articles_path = os.path.join(repo_path, "CSDN_articles")
        
    def check_git_setup(self):
        """检查Git环境配置"""
        try:
            # 检查Git是否安装
            result = subprocess.run(['git', '--version'], 
                                  capture_output=True, text=True)
            if result.returncode != 0:
                print("❌ Git未安装或不可用")
                return False
            
            print(f"✅ Git版本: {result.stdout.strip()}")
            
            # 检查仓库是否存在
            if not os.path.exists(os.path.join(self.repo_path, '.git')):
                print("❌ 当前目录不是Git仓库")
                return False
                
            return True
        except Exception as e:
            print(f"❌ Git环境检查失败: {e}")
            return False
    
    def configure_git_user(self, username, email):
        """配置Git用户信息"""
        try:
            subprocess.run(['git', 'config', 'user.name', username], 
                         cwd=self.repo_path, check=True)
            subprocess.run(['git', 'config', 'user.email', email], 
                         cwd=self.repo_path, check=True)
            print(f"✅ Git用户配置完成: {username} <{email}>")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Git用户配置失败: {e}")
            return False
    
    def create_github_repo(self, repo_name, description="", private=False):
        """创建GitHub仓库"""
        if not self.github_token:
            print("❌ 未提供GitHub访问令牌")
            return False
            
        try:
            import requests
            
            headers = {
                'Authorization': f'token {self.github_token}',
                'Accept': 'application/vnd.github.v3+json'
            }
            
            data = {
                'name': repo_name,
                'description': description,
                'private': private,
                'auto_init': False
            }
            
            response = requests.post(
                'https://api.github.com/user/repos',
                headers=headers,
                json=data
            )
            
            if response.status_code == 201:
                repo_info = response.json()
                self.repo_url = repo_info['clone_url']
                print(f"✅ GitHub仓库创建成功: {repo_info['html_url']}")
                return True
            else:
                print(f"❌ 创建仓库失败: {response.text}")
                return False
                
        except ImportError:
            print("❌ 请安装requests库: pip install requests")
            return False
        except Exception as e:
            print(f"❌ 创建仓库异常: {e}")
            return False
    
    def add_articles_to_git(self):
        """将文章添加到Git"""
        try:
            # 添加所有文章文件
            subprocess.run(['git', 'add', 'CSDN_articles/*'], 
                         cwd=self.repo_path, check=True)
            
            # 添加上传脚本
            subprocess.run(['git', 'add', 'upload_to_github.py'], 
                         cwd=self.repo_path, check=True)
            
            print("✅ 文章文件已添加到Git暂存区")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 添加文件到Git失败: {e}")
            return False
    
    def commit_changes(self, commit_message):
        """提交更改"""
        try:
            subprocess.run(['git', 'commit', '-m', commit_message], 
                         cwd=self.repo_path, check=True)
            print(f"✅ 提交成功: {commit_message}")
            return True
        except subprocess.CalledProcessError as e:
            if "nothing to commit" in str(e):
                print("⚠️  没有新的更改需要提交")
                return True
            print(f"❌ 提交失败: {e}")
            return False
    
    def push_to_github(self):
        """推送到GitHub"""
        try:
            # 如果指定了仓库URL，则添加remote
            if self.repo_url:
                subprocess.run(['git', 'remote', 'add', 'origin', self.repo_url], 
                             cwd=self.repo_path, check=False)
            
            # 推送代码
            subprocess.run(['git', 'push', '-u', 'origin', 'main'], 
                         cwd=self.repo_path, check=True)
            print("✅ 代码已成功推送到GitHub")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ 推送失败: {e}")
            return False
    
    def generate_article_index(self):
        """生成文章索引页面"""
        index_content = """# 视频监控平台技术文章合集

这个仓库包含了华又科技视频监控平台各个工程项目的技术文章和源码。

## 文章目录

"""
        
        # 读取文章列表
        articles = []
        if os.path.exists(self.articles_path):
            for file in os.listdir(self.articles_path):
                if file.endswith('.md') and file != 'README.md':
                    articles.append(file)
        
        # 按字母顺序排序
        articles.sort()
        
        # 生成索引内容
        for article in articles:
            article_name = article.replace('.md', '')
            index_content += f"- [{article_name}](./CSDN_articles/{article})\n"
        
        index_content += """

## 源码获取

关注微信公众号【华又科技】获取完整工程源码。

## 技术栈

- 开发环境：Visual Studio 2017
- 编程语言：C++17
- 核心框架：MFC、Duilib、Live555
- 协议支持：SIP、RTSP、GB/T 28181

---
*持续更新中...*
"""
        
        # 写入索引文件
        index_path = os.path.join(self.repo_path, 'README.md')
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(index_content)
        
        print("✅ 文章索引页面已生成")
        return True
    
    def upload_all(self, commit_msg=None):
        """执行完整的上传流程"""
        print("🚀 开始GitHub上传流程...")
        
        # 1. 检查环境
        if not self.check_git_setup():
            return False
        
        # 2. 生成索引
        self.generate_article_index()
        
        # 3. 添加文件
        if not self.add_articles_to_git():
            return False
        
        # 4. 提交更改
        if not commit_msg:
            commit_msg = f"Update articles - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        if not self.commit_changes(commit_msg):
            return False
        
        # 5. 推送到GitHub
        if not self.push_to_github():
            return False
        
        print("🎉 所有文章已成功上传到GitHub！")
        return True

def main():
    parser = argparse.ArgumentParser(description='GitHub文章上传工具')
    parser.add_argument('--repo-path', default='.', help='仓库路径')
    parser.add_argument('--token', help='GitHub访问令牌')
    parser.add_argument('--repo-url', help='GitHub仓库URL')
    parser.add_argument('--username', help='Git用户名')
    parser.add_argument('--email', help='Git邮箱')
    parser.add_argument('--message', help='提交信息')
    parser.add_argument('--create-repo', action='store_true', help='创建新仓库')
    parser.add_argument('--repo-name', help='仓库名称')
    
    args = parser.parse_args()
    
    uploader = GitHubUploader(args.repo_path, args.token, args.repo_url)
    
    # 配置Git用户
    if args.username and args.email:
        uploader.configure_git_user(args.username, args.email)
    
    # 创建仓库（如果需要）
    if args.create_repo and args.repo_name:
        description = "华又科技视频监控平台技术文章和源码分享"
        uploader.create_github_repo(args.repo_name, description)
    
    # 执行上传
    uploader.upload_all(args.message)

if __name__ == "__main__":
    main()