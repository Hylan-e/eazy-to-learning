import os, sys
sys.path.insert(0, os.getcwd())
from figkit import Canvas
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets")

# 1 PLC 扫描周期
c=Canvas(1100,680,title="PLC 的扫描周期：输入采样 → 程序执行 → 输出刷新",subtitle="示意图（非比例） · 一个循环称为一次扫描（scan）")
boxes=[(70,"① 输入采样\n读入输入映像"),(420,"② 程序执行\n按顺序执行用户程序"),(770,"③ 输出刷新\n写输出映像到端子")]
for x,txt in boxes:
    c.panel(x,260,270,150,fill=(225,240,252),border=(90,130,170))
    a,b=txt.split("\n")
    c.text((x+18,285),a,20,bold=True); c.text((x+18,330),b,16)
c.arrow((340,335),(420,335),width=3); c.arrow((690,335),(770,335),width=3)
c.arrow((905,410),(905,500),width=3)
c.polyline([(905,500),(205,500)],color=c.GRAY,width=3)
c.arrow((205,500),(205,410),width=3)
c.text((430,510),"下一次扫描",18,color=c.MUTED)
c.text((70,570),"扫描时间 = 输入采样 + 程序执行 + 输出刷新（另有系统开销）；一个扫描内输入状态可能不更新",16,color=c.MUTED)
c.text((70,605),"因此：需要快速响应的信号 → 用高速计数/中断，而不只是普通输入点",16,color=c.MUTED)
c.save("plc-scan-cycle.png",outdir=out)

# 2 系统框图
c=Canvas(1100,560,title="PLC 控制步进电机：脉冲 + 方向",subtitle="示意图（非比例） · 开环控制（无位置反馈则无失步检测）")
c.panel(70,210,230,130,fill=(225,240,252),border=(90,130,170)); c.text((105,245),"PLC",26,bold=True); c.text((105,290),"高速脉冲输出",15)
c.panel(420,210,270,130,fill=(255,236,200),border=(180,150,100)); c.text((447,240),"步进驱动器",22,bold=True); c.text((447,285),"细分/电流设置",15)
c.panel(810,210,220,130,fill=(225,240,252),border=(90,130,170)); c.text((840,245),"步进电机",22,bold=True); c.text((840,290),"+ 丝杠/负载",15)
c.arrow((300,255),(420,255),width=3); c.arrow((690,255),(810,255),width=3)
c.text((310,215),"PUL（脉冲）",15,bold=True); c.text((310,300),"DIR（方向）",15,bold=True)
c.text((700,215),"A+/A− B+/B−",15)
c.text((70,400),"脉冲数 → 转角/位移；脉冲频率 → 转速；DIR → 转向",18,bold=True)
c.text((70,440),"脉冲数 N → 位移 s = (N ÷ 每转脉冲数) × 丝杠导程",17)
c.text((70,475),"每转脉冲数 = 360° ÷ 步距角 × 细分倍数",17)
c.save("plc-stepper-system.png",outdir=out)

# 3 脉冲时序
c=Canvas(1100,620,title="脉冲序列：频率决定速度，数量决定位置",subtitle="示意图（非比例） · 以单脉冲（PUL）+ 方向电平（DIR）为例")
y=300
pts=[(80,y)]
for i in range(5):
    x=80+i*180
    pts += [(x,y),(x,y-120),(x+70,y-120),(x+70,y)]
c.polyline(pts,color=(32,96,200),width=3)
c.text((80,150),"PUL：每个有效边沿 → 一步（或一个细分步）",16,color=(32,96,200))
c.text((80,460),"一个周期 T → 频率 f = 1/T；转速 n = f × θs ÷ 360°（r/min，θs 用度）",16,bold=True)
c.text((80,500),"图中 5 个脉冲 → 走 5 步；DIR 恒为高 → 方向不变",16)
c.polyline([(80,545),(900,545)],color=(20,140,60),width=3)
c.text((80,555),"DIR",16,color=(20,140,60),bold=True)
c.save("pulse-timing.png",outdir=out)
print("done")
