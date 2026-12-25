# VibeKey C5

一块面向 AI 编程工作流的 **ESP32-C5 桌面控制面板**。R1 载板提供六个独立按键、三个带按压的旋钮、SPI 屏幕、RGB 状态灯和双 PDM 麦克风接口，计划配合 [vibetty](https://github.com/second-state/vibetty) 一类的电脑端终端桥接工具使用。

[English](README.md) · [KiCad 工程](hardware/r1/VibeKey_C5_R1.kicad_pro) · [R1 审阅指南](docs/r1-review.md) · [制造审阅文件](fabrication/r1/)

![VibeKey C5 R1 的 KiCad 正面渲染，可见六键、三个旋钮安装位和外设接口](docs/images/r1-top.webp)

## R1 的硬件设计

| 模块 | 实现 |
| --- | --- |
| 操作输入 | 六个 B3F-1000 按键、三个 EC11E15204A3 编码器。PCA9535CPW 读取九路开关，旋钮 A/B 相直连主控。 |
| 显示与反馈 | 八针 SPI 屏幕接口，背光支持 PWM。WS2812B 通过 AHCT 电平转换输出 RGB 状态。 |
| 语音输入 | 两个 PDM 麦克风模块接口，共享时钟和数据线，以不同的选择脚电平区分左右声道。 |
| 载板 | ESP32-C5-DevKitC-1 v1.2 底面安装，88 × 117 mm 双层板，四个直径 3.2 mm 的非金属化安装孔，开发板天线区域设有禁铜区。 |

硬件为接受、拒绝、重试、导航和语音采集等操作提供输入输出接口。配套脚本用于 MicroPython 下的按键、旋钮与 RGB 初测。完整终端联动需要适配固件和电脑端桥接。

## 工程资料

- KiCad 10 原理图、PCB、工程文件和项目本地符号及封装库。 [工程目录](hardware/r1/)
- 原理图 PDF、1:1 装配图、BOM、贴片坐标以及供样板核对的 Gerber 和钻孔文件。 [制造审阅目录](fabrication/r1/)
- R1 接口定义、检查命令，以及下单、上电和连接外设前的核对事项。 [R1 审阅指南](docs/r1-review.md)

**验证状态。** 用 KiCad 10.0.6 和 R1 工程规则复跑后，ERC、DRC、未连接项和原理图与 PCB 一致性问题均为 0。Gerber 压缩包内容与校验值已核对。装配配合、上电功能、无线表现和双麦录音仍待实物验证。

## 来源与许可

R1 依据 VibeKey C5 参考电气设计重新完成载板布局，采用模块接口与插件式操作件。本仓库记录 R1 的实现。随工程附带的 KiCad 标准封装保留上游许可。终端桥接工具与另行取得的固件各自适用其条款。 [来源与许可范围](docs/attribution.md)

复核工程可从 [R1 审阅指南](docs/r1-review.md) 开始，按原理图、制造资料和分阶段验收检查。
