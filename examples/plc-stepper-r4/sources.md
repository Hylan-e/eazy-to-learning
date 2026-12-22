# 图片来源（plc-stepper-r4）

三张图全部 **Figkit 自绘**（`make_plc_stepper_figures.py`，同一脚本、同一风格），未使用外部图片。

| 文件 | 用途 | 说明 |
|---|---|---|
| `assets/plc-scan-cycle.png` | §2 扫描周期 | 输入采样 → 程序执行 → 输出刷新 的循环框图 |
| `assets/plc-stepper-system.png` | §3 信号链 | PLC → 驱动器 → 步进电机 + 丝杠；PUL/DIR/相位线标注 |
| `assets/pulse-timing.png` | §4 脉冲 | 5 个脉冲、DIR 恒高的时序；T=1/f，n=fθs/360° |

- 全部为**示意图（非比例）**，图副标题已注明。
- 图中 1.8°、16 细分、5 mm 导程等为示例参数。
- 自检：三张均 read_image 人工查看过，未见缺字或明显重叠。