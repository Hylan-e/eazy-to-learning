# 图片来源与用途（liquid-pressure-r3）

本样本**未使用任何外部图片**；三张图均由 **Figkit** 自绘（`make_liquid_figures.py`，同一脚本、同一风格）。

| 文件 | 类型 | 用途 | 生成方式 |
|---|---|---|---|
| `assets/liquid-column.png` | 原理示意图（1100×720） | §4 液柱/液面/测压点 A/竖直深度 h/各向压强 | Figkit `Canvas` 自绘 |
| `assets/layered-liquid.png` | 原理示意图（1100×720） | §6 分层液体：ρ1、ρ2、h1、h2、底面增量 | Figkit 自绘 |
| `assets/pressure-vs-force.png` | 原理示意图（1100×720） | §7 p 与 F：A 面、F=pA、ΔA → p=ΔF/ΔA | Figkit 自绘 |

## 说明

- 全部为**示意图（非比例）**，已在图副标题中标明。
- 图中数值（ρ=850/1000 kg/m³ 等）标为“示例”，不是固定常数。
- 自检记录：`liquid-column` 中 “A 测压点” 标签与右向箭头有轻微重叠（已知，非阻塞）；`pressure-vs-force` 初次渲染单位上标缺失（`kg·m⁻¹·s⁻²` 显示为方框）→ 改为 `kg/(m·s²)` 重绘后已查看通过。
- 无第三方许可问题（自制图）。