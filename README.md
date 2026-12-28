# MatePad 11 DBY-W09 · Android 12L

[English](README.en.md)

一台平板、八轮移植测试的记录。以下结果来自当时的使用反馈，未做长期稳定性测试。这里没有可刷入的 ROM。

| 项目 | 观察结果 |
|---|---|
| 启动与显示 | 能启动，120 Hz 和 Adreno 650 硬件加速可用 |
| 网络与应用 | Wi-Fi、ADB、Google Play 登录和安装、YouTube 播放可用 |
| 音频 | 内置扬声器正常。蓝牙能连接，媒体播放无声 |
| 其他故障 | 相机不可用，部分设置页面闪退 |
| 权限 | KernelPatch 的 su 返回 UID 0，仍受 SELinux shell 域限制。安装了 APatch 管理器，未找到服务和 resetprop，模块不可用 |

## 蓝牙排查停在哪里

第八轮仍能读到以下三个值，蓝牙媒体仍无声。

| 属性 | 值 |
|---|---|
| persist.bluetooth.a2dp_offload.disabled | true |
| persist.vendor.btstack.enable.splita2dp | false |
| persist.vendor.qcom.bluetooth.enable.splita2dp | false |

新增的 persist.bluetooth.bluetooth_audio_hal.disabled 没有读到。旧 A2DP 驱动和配置文件存在，但无法据此确认系统选用了哪份策略。下一步应核对运行时音频路由与实际加载的配置。尚未证实 HAL 不兼容。

## 离线检查

使用 Python 3。将示例参数换成本地有权分析的文件或目录。脚本不连接设备。

- python policy.py LIBRARY 检查 ELF 动态符号表是否有已定义的 loadConfigEv 相关符号。需要 pyelftools。合并了两份分析草稿，去掉固定地址和反汇编输出。没有符号也不能排除该功能。
- python layout.py SYSTEM_DIR 检查离线 system 目录中的三组 APK。由镜像写入草稿改写，只报告文件是否存在，不验证签名、权限、认证或登录。

Android 12L 的登录结果不能推及鸿蒙 4.2.0.213。此处未验证鸿蒙恢复或 GMS 安装。

独立研究，与华为和 Google 无隶属关系。商标仅用于说明兼容性。请勿提交固件、应用包、密钥、设备标识、原始日志或个人路径。
