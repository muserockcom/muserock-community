# MuseRock 硬件插件协议草案 0.1

此草案定义一个可离线测试的请求与响应示例。真实传输方式、宿主 ABI 和设备授权接口尚未定稿。不能把示例直接安装到桌面 App。

## 发现与权限

[示例清单](../examples/manifest.json) 声明插件 ID、版本、发布者、协议版本、模拟设备 ID、能力和权限。宿主在执行前检查兼容性、审核记录和用户授权。只显示已加载且当前设备可用的能力。0.1 示例只接受完全匹配的协议版本。

正式版进程内插件必须匹配 MuseRock 审核过的构建及依赖摘要。黑名单优先，未知文件默认不执行。公开源码、签名、用户同意均不能取代白名单。建议提供源码提交、许可证、依赖、构建步骤和产物摘要。新构建需要重新核验。不要通过 Issue 分发 DLL。

## 虚拟灯请求

示例进程从标准输入逐行读取 UTF-8 JSON 对象，每行返回一个 JSON 对象。字段名区分大小写。每条请求仅包含下列四个字段。

| 字段 | 约束 |
| --- | --- |
| protocol | 字符串 0.1 |
| requestId | 每个请求唯一的非空字符串，最多 64 字符 |
| deviceId | virtual.lamp.1 |
| command | lamp.get、lamp.on 或 lamp.off |

状态默认关闭。开关是幂等的设置操作。成功返回 requestId、UTC 时间戳 timestamp、status 为 confirmed 和布尔值 power。只有虚拟设备确认状态才返回 confirmed。真实设备仅发送成功时不得冒充确认。无回读时应提示状态未知，重连先查询，不能盲目重放命令。

错误返回 status 为 error 和 code，状态不变。解析失败或请求编号无效时 requestId 为 null。错误码包括 invalid_request、unsupported_version、unknown_device 和 unsupported_command。修正请求后可重试。示例不访问网络、文件或物理设备。

## 后续讨论

相机需要区分指令发送、机身确认、文件写入完成及下载校验。摄影灯可扩展亮度和色温范围。新增权限必须再次告知用户。欢迎通过 [设备与插件](https://github.com/tstmar/muserock-community/issues/new?template=03-plugin.yml) 讨论，不要提交未经授权的厂商协议或代码。
