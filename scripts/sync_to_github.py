#!/usr/bin/env python3
"""
同步知识库到GitHub
需要用户先在GitHub上创建远程仓库
"""

import os
import sys
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent


def run_command(cmd, cwd=None):
    """执行命令并返回结果"""
    result = subprocess.run(
        cmd,
        shell=True,
        cwd=cwd or BASE_DIR,
        capture_output=True,
        text=True
    )
    return result.returncode, result.stdout, result.stderr


def check_git_installed():
    """检查git是否安装"""
    code, stdout, stderr = run_command("which git")
    if code != 0:
        print("错误: 未安装git，请先安装")
        return False
    return True


def check_github_cli():
    """检查GitHub CLI是否安装"""
    code, _, _ = run_command("which gh")
    return code == 0


def sync_to_github():
    """同步到GitHub"""
    print("=" * 50)
    print("肝癌知识库 GitHub 同步工具")
    print("=" * 50)

    # 检查git
    if not check_git_installed():
        return False

    # 检查git状态
    code, stdout, stderr = run_command("git status")
    if code != 0:
        print("错误: 无法执行git命令")
        return False

    # 初始化git仓库（如果尚未初始化）
    if not (BASE_DIR / ".git").exists():
        print("\n初始化Git仓库...")
        code, stdout, stderr = run_command("git init")
        if code != 0:
            print(f"错误: git init失败 - {stderr}")
            return False
        print("[OK] Git仓库已初始化")

    # 检查远程仓库配置
    print("\n检查远程仓库配置...")
    code, stdout, stderr = run_command("git remote -v")

    if "origin" not in stdout:
        print("\n未配置远程仓库，请按以下步骤操作:")
        print("\n1. 访问 https://github.com/new 创建名为 'liver-cancer-kb' 的仓库")
        print("   - 选择 Public (公开)")
        print("   - 不要勾选 'Add a README file'")
        print("\n2. 创建仓库后，运行以下命令配置远程地址:")
        print("   git remote add origin git@github.com:lockwang127/liver-cancer-kb.git")
        print("\n3. 然后重新运行此脚本")
        return False

    print("[OK] 远程仓库已配置")

    # 检查是否有未提交的更改
    code, stdout, stderr = run_command("git status --porcelain")
    if stdout.strip():
        print("\n有未提交的更改，正在提交...")
        run_command("git add -A")
        code, stdout, stderr = run_command('git commit -m "更新肝癌知识库"')
        if code == 0:
            print("[OK] 更改已提交")
        else:
            print(f"错误: 提交失败 - {stderr}")
            return False

    # 推送到GitHub
    print("\n推送到GitHub...")
    code, stdout, stderr = run_command("git push -u origin main")

    if code == 0:
        print("[OK] 成功推送到GitHub!")
        print("\n知识库地址: https://github.com/lockwang127/liver-cancer-kb")
        return True
    else:
        print(f"错误: 推送失败 - {stderr}")
        print("\n可能需要:")
        print("1. 检查SSH密钥配置")
        print("2. 运行: ssh -T git@github.com 测试连接")
        return False


if __name__ == "__main__":
    success = sync_to_github()
    sys.exit(0 if success else 1)
