# -*- coding: utf-8 -*-
"""
备份.py - 个人管理系统自动备份脚本

用法：pythonw 备份.py（建议用计划任务「登录时」触发 + 每日定时）
使用前：改下面的 SOURCE / TARGET / LOG
"""
import os, subprocess, datetime

SOURCE = r"D:\管理系统"           # TODO: 源目录（你的系统根目录）
TARGET = r"E:\管理系统备份"        # TODO: 备份目标（建议另一块盘）
LOG = r"E:\管理系统备份日志.txt"    # TODO: 日志（放备份目录之外，避免被镜像误删）


def log(msg):
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(msg + '\n')


def main():
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    drive = os.path.splitdrive(TARGET)[0]
    # 目标盘检测：盘未连接则跳过，不报错不卡死
    if not os.path.exists(drive + '\\'):
        log(f'{now} 跳过：目标盘 {drive} 未连接')
        return
    # robocopy /MIR 镜像（源→目标，目标多余文件会被删除）
    cmd = f'robocopy "{SOURCE}" "{TARGET}" /MIR /R:1 /W:1 /NFL /NDL /NJH /NJS'
    r = subprocess.run(cmd, shell=True, capture_output=True,
                       text=True, encoding='gbk', errors='ignore')
    log(f'{now} robocopy 返回码 {r.returncode}')


if __name__ == '__main__':
    main()
