# VibeKey C5 R1 审阅指南

R1 是基于 ESP32-C5-DevKitC-1 v1.2 N16R8 的模块载板。以下引脚、制造文件和检查结果均对应 R1。

## 可编辑工程与验证

用 **KiCad 10.0.6** 打开 [工程文件](../hardware/r1/VibeKey_C5_R1.kicad_pro)。原理图、PCB、本地符号、封装与库表保持在同一目录。KiCad 标准 3D 模型可随 KiCad 安装。预览图中部分模块只显示接口、封装或安装位置。

从仓库根目录运行：

```text
mkdir checks
kicad-cli sch erc --format json --exit-code-violations -o checks/erc.json hardware/r1/VibeKey_C5_R1.kicad_sch
kicad-cli pcb drc --format json --schematic-parity --exit-code-violations -o checks/drc.json hardware/r1/VibeKey_C5_R1.kicad_pcb
```

[本次检查记录](validation.md)列出了 KiCad 报告中的启用范围。规则、封装或布线发生变化时，重新检查并导出制造文件。

## 接口对照

| 接口 | R1 引脚或约束 |
| --- | --- |
| A1 | DevKit v1.2 底面安装，原厂排针脚距 2.54 mm、排距 22.86 mm。USB 朝板边，天线投影保持净空。 |
| J3 LCD | 1 至 8 脚依次为 GND、3V3、SCLK、MOSI、RST、DC、CS、BL。接屏前核对实际模组顺序及背光驱动。 |
| J4/J5 PDM | 1 至 5 脚依次为滤波后 3V3、GND、CLK、DATA、SEL。J4 的 SEL 为低电平，J5 为高电平。确认两只模块都在非输出时隙释放数据线，再并接 DATA。 |
| J6 测量 | 方形 1 脚起依次为 GND、3V3、5V，用于测量。供电从 A1 的单个 USB 口进入。 |
| U1 输入 | PCA9535CPW 地址为 `0x20`，I²C 使用 GPIO2/3，六键和三个旋钮按压为低电平有效。 |
| 旋钮 A/B | 三组分别为 GPIO0/1、GPIO4/5、GPIO11/12，旋钮按压走 U1。GPIO0/1 的启动状态和 GPIO11/12 的控制台复用要在实板上核对。 |
| R30 | 默认不装，先轮询 U1。确认 GPIO25 中断和复位行为后再决定是否装 R30。GPIO28 保留给启动，GPIO15 由 PSRAM 占用。 |

## 样板审核

[制造目录](../fabrication/r1/)提供 Gerber、分离的 PTH/NPTH 钻孔、BOM、贴片坐标和装配图。候选工艺为双层 1.6 mm FR-4、1 oz 铜、无铅喷锡。主供电走线 0.45 mm，PDM 时钟 0.28 mm，常规信号 0.20 mm。用板厂预览与 1:1 装配图确认以下项目，再决定下单。

1. 确认 88 × 117 mm 板框、四个 Ø3.2 mm 安装孔和六条编码器金属化槽。编码器槽设计为 1.5 × 2.8 mm，实际加工公差与固定脚插装需要复核。
2. 打印装配图时选 100% 实际尺寸，用手头的 DevKit、LCD、两只 PDM 模块、接插件和旋钮检查位置、方向、堆叠高度、开窗与插拔空间。
3. 贴片前核对 BOM 装配状态和坐标旋转。R30 保持 DNP。核对模块 3.3 V 逻辑与供电要求。

## 分阶段上电

1. 断电检查短路、焊桥与器件方向，再从 A1 的单个 USB 口限流上电。在 J6 测量 3.3 V 和 5 V。
2. 在专用测试板已有 MicroPython ESP32_GENERIC_C5 的情况下，上传 [bringup.py](../tools/bringup.py)，在 REPL 执行 `import bringup; bringup.input_test(30)`。记录 `0x20` 是否应答，逐个按键、按压旋钮并检查其正反向计数。
3. 用 `bringup.rgb_test()` 核对红、绿、蓝及熄灭状态。接屏后分别检查纯色、背光调节和复位。
4. 先接单只 PDM 麦克风，检查时钟和单通道数据，再验证共享数据线与左右声道。用实际固件和兼容主机桥接工具验收整套交互。

## 规格书

- [ESP32-C5-DevKitC-1 用户指南](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html)
- [ESP32-C5-DevKitC-1 v1.2 尺寸图](https://dl.espressif.com/dl/schematics/Dimension_esp32-c5-devkitc-1_v1.2_20250509.pdf)
- [NXP PCA9535 数据手册](https://www.nxp.com/docs/en/data-sheet/PCA9535_PCA9535C.pdf)
- [TI SN74AHCT1G125 数据手册](https://www.ti.com/lit/ds/symlink/sn74ahct1g125.pdf)
