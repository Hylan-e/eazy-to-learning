import os, sys
sys.path.insert(0, os.getcwd())
from figkit import Canvas
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets")

# 1 液柱与深度
c=Canvas(1100,720,title="静止液体中的压强：深度从液面竖直量起",subtitle="示意图（非比例） · 开口容器 · 液体静止 · 密度均匀 ρ · 重力加速度 g")
x0,y0,x1,y1=330,230,770,540
c.panel(x0,y0,x1-x0,y1-y0,fill=(225,240,252),border=(90,130,170))
c.polyline([(x0-20,y0),(x1+20,y0)],color=(32,96,200),width=3)
c.text((x1+30,y0-10),"液面（压强 p0）",16,color=(32,96,200),bold=True)
A=(560,400)
c.arrow((A[0]-70,y0),(A[0]-70,A[1]),color=(26,31,40),width=2)
c.text((A[0]-110,(y0+A[1])//2),"h",22,bold=True)
c.dot(A,8,color=(220,30,30)); c.text((A[0]+15,A[1]-4),"A 测压点",18,color=(220,30,30),bold=True)
c.arrow(A,(A[0],A[1]+70),color=(20,140,60),width=2); c.arrow(A,(A[0]+70,A[1]),color=(20,140,60),width=2); c.arrow(A,(A[0]-70,A[1]),color=(20,140,60),width=2)
c.text((A[0]+75,A[1]+52),"p = p0 + ρgh",17,color=(20,140,60),bold=True)
c.text((x0,600),"深度 h = 测压点到液面的竖直距离（不是沿容器壁的路径长度）",16,color=c.MUTED)
c.text((x0,640),"同一连通静止液体、同一深度：各方向压强相等",16,color=c.MUTED)
c.save("liquid-column.png",outdir=out)

# 2 分层液体
c=Canvas(1100,720,title="分层静止液体：每层各用 ρ 和 h",subtitle="示意图（非比例） · 液体静止 · 水平界面 · 每层密度均匀")
x0,x1=360,740; ytop,ymid,ybot=200,380,560
c.panel(x0,ytop,x1-x0,ymid-ytop,fill=(255,236,200),border=(180,150,100))
c.panel(x0,ymid,x1-x0,ybot-ymid,fill=(210,232,250),border=(120,150,190))
c.text((x0+20,ytop+40),"油  ρ1（示例 850 kg/m³）",17,bold=True)
c.text((x0+20,ymid+40),"水  ρ2（示例 1000 kg/m³）",17,bold=True)
c.text((x1+10,ytop+10),"p0（液面）",15,color=(32,96,200))
c.arrow((x1+60,ytop),(x1+60,ymid),width=2); c.text((x1+70,(ytop+ymid)//2),"h1",18,bold=True)
c.arrow((x1+60,ymid),(x1+60,ybot),width=2); c.text((x1+70,(ymid+ybot)//2),"h2",18,bold=True)
c.text((330,610),"底面处相对液面的压强增量：Δp = g(ρ1h1 + ρ2h2)",18,bold=True)
c.text((330,650),"每层用自己的密度与该层竖直厚度；密度不同不能合并成一层",15,color=c.MUTED)
c.save("layered-liquid.png",outdir=out)

# 3 压强与压力
c=Canvas(1100,720,title="压强 p 与压力 F：单位面积受力 vs 合力",subtitle="示意图（非比例） · 均匀压强垂直作用于平面")
c.panel(300,300,500,120,fill=(225,240,252),border=(90,130,170))
c.text((300,255),"平面，面积 A（均匀受压）",17)
for i in range(6):
    xx=340+i*80
    c.arrow((xx,290),(xx,322),color=(20,140,60),width=2)
c.text((820,320),"F = pA",22,bold=True,color=(20,140,60))
c.panel(330,470,80,60,fill=(255,236,200),border=(180,150,100))
c.text((430,480),"一小块面积 ΔA 上的受力 ΔF",16)
c.text((430,515),"p = ΔF/ΔA（该点压强）",18,bold=True)
c.text((300,600),"单位：Pa = N/m² = kg/(m·s²)",16,color=c.MUTED)
c.text((300,635),"若压强分布不均匀：F = ∫ p dA，不能直接用单一 p 乘 A",16,color=c.MUTED)
c.save("pressure-vs-force.png",outdir=out)
print("done")
