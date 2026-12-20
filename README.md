# Trime Merge Alerts · 同文词库合并提醒

适用于 [同文输入法 v3.3.13](https://github.com/osfans/trime/tree/v3.3.13) 的非官方 Android 源码补丁。后台合并成功时保持安静，自动重试仍失败时提醒一次。诊断页可以生成便于分享的摘要。

[查看补丁](merge-alerts.patch) · [版本记录](CHANGELOG.md) · [许可证](LICENSE)

## 提醒规则

| 后台任务结果 | 应用行为 |
| --- | --- |
| 第一次失败 | 请求 WorkManager 重试，暂不提醒 |
| 重试仍失败 | 通过独立的「词库合并失败」分类提醒 |
| 故障持续 | 已发出提醒后不重复打扰 |
| 合并恢复 | 撤销旧提醒，下次故障可再次提醒 |

提醒只显示固定原因，涵盖合并超时、存储不可用、引擎未完成和其他同步异常。通知点击后打开同文。应用先安排后台任务，再初始化通知分类。通知服务临时不可用时，下次失败可以重新尝试发送。

补丁关闭例行维护的进度和完成提示，保留原有部署失败诊断。它不改变同步周期、词库格式、存储方式和网络权限，不提供跨设备传输服务。

## 诊断隐私

- 日志页保留本机详情。「导出摘要」和可用时的「复制摘要」仅输出来源类别、日志等级和已知故障计数。默认文件名为 `trime-diagnostics.txt`。
- 主题诊断的复制和分享仅输出检查状态、问题等级、问题代码和数量。摘要不附带设备、构建者、主题名称、路径、词条、原始日志或异常堆栈。
- 摘要只统计当前可见日志缓冲区中的已知格式，不能用来判断历史同步是否全部成功。本机原始日志、系统错误报告和截图仍可能包含个人信息，分享前请检查。

## 应用补丁

请在新的工作目录中使用原版 v3.3.13。补丁已包含全部改动，无需叠加其他版本。从本仓库根目录执行以下命令。

```sh
git clone --branch v3.3.13 --recurse-submodules https://github.com/osfans/trime.git trime
cd trime
git apply --check ../merge-alerts.patch
git apply ../merge-alerts.patch
```

按[上游构建说明](https://github.com/osfans/trime/blob/v3.3.13/README_sc.md)准备环境。以下命令在刚才的 `trime` 目录中执行，Windows 可使用 `.\gradlew.bat`。

```sh
./gradlew :app:testDebugUnitTest --tests com.osfans.trime.util.MergePrivacyTest
./gradlew :app:assembleDebug
```

调试版本使用上游的 `.debug` 后缀。正式版沿用上游包名，签名不同的安装包无法直接覆盖官方版本。切换输入法前请先备份用户数据。若自行分发安装包，请检查构建变量 `CI_NAME` 与 `BUILD_GIT_REPO`，避免将本机 Git 姓名及私人仓库地址写入构建信息。

要撤销补丁，先保存后续修改，再在同一目录中执行以下命令。

```sh
git apply --reverse --check ../merge-alerts.patch
git apply --reverse ../merge-alerts.patch
```

## 启用与限制

1. 在同文的「配置」中开启后台定时同步。
2. 允许应用发送通知，为「词库合并失败」开启需要的提醒方式。
3. 新建的「Rime 守护程序」分类使用低优先级。已存在的分类沿用系统设置，升级后可手动设为静默。

系统未调度任务、应用被系统暂停或通知被禁用时，可能收不到提醒。上游对部分单文件错误只做记录，整体任务仍可能报告成功。本补丁依据后台任务结果判断，不能逐文件核验或确认远端传输。

## 来源与许可

本项目独立于 Rime 和 Trime 官方团队。原始代码版权归 Rime community 和上游贡献者所有。2026-12-20 修改了合并提醒、通知异常处理及诊断摘要，保留上游相关版权和许可声明。补丁按 [GPL-3.0-or-later](LICENSE) 提供。
