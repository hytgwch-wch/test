#!/usr/bin/env python3
"""
简单的系统监控脚本（演示版本）
- 每隔5秒检查磁盘空间和CPU使用率
- 如果磁盘使用率超过90%就打印警告
- 只运行3个周期后自动停止（用于演示）
"""

import psutil
import time
import os
import sys

def get_disk_usage():
    """获取磁盘使用率"""
    # 在Windows上，我们通常关心C盘的使用情况
    if os.name == 'nt':  # Windows
        partitions = psutil.disk_partitions()
        disk_info = []
        for partition in partitions:
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                usage_percent = (usage.used / usage.total) * 100
                disk_info.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'usage_percent': usage_percent
                })
            except PermissionError:
                # 跳过没有权限访问的分区
                continue
        return disk_info
    else:  # Linux/Mac
        usage = psutil.disk_usage('/')
        return [{
            'device': '/',
            'mountpoint': '/',
            'usage_percent': (usage.used / usage.total) * 100
        }]

def get_cpu_usage():
    """获取CPU使用率"""
    return psutil.cpu_percent(interval=1)

def monitor_system_demo():
    """演示版监控函数 - 只运行3个周期"""
    print("开始系统监控演示...")
    print("将运行3个周期后自动停止")
    print("-" * 50)

    try:
        for cycle in range(3):
            print(f"第 {cycle + 1} 个监控周期:")

            # 获取CPU使用率
            cpu_usage = get_cpu_usage()

            # 获取磁盘使用情况
            disk_info = get_disk_usage()

            # 打印当前状态
            print(f"时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"CPU使用率: {cpu_usage:.1f}%")

            # 检查每个磁盘分区
            warning_issued = False
            for disk in disk_info:
                usage_percent = disk['usage_percent']
                mountpoint = disk['mountpoint']
                print(f"磁盘 {mountpoint} 使用率: {usage_percent:.1f}%")

                # 检查是否超过90%
                if usage_percent > 90:
                    print(f"⚠️  警告: 磁盘 {mountpoint} 使用率超过90% ({usage_percent:.1f}%)!")
                    warning_issued = True

            if not warning_issued:
                print("所有磁盘使用率正常")

            print("-" * 50)

            # 如果不是最后一个周期，等待5秒
            if cycle < 2:
                time.sleep(5)

        print("演示完成！完整的监控脚本会持续运行直到手动停止。")

    except KeyboardInterrupt:
        print("\n监控被用户中断")
        sys.exit(0)
    except Exception as e:
        print(f"发生错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    # 检查是否安装了psutil
    try:
        import psutil
    except ImportError:
        print("错误: 未安装psutil库")
        print("请运行: pip install psutil")
        sys.exit(1)

    monitor_system_demo()