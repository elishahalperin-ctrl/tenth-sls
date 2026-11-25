import sys; sys.argv=["x"]
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import check_fit as C, bin_prints as B
F,_=C.fixed("build"); M=C.moving("build",-15); P={**F,**M}
# name: (explode dz, colour, label, step)
G=(0.45,0.65,0.55); MET=(0.8,0.8,0.85); BL=(0.35,0.55,0.85); OR=(0.9,0.6,0.3)
plan={
 "piston_base":(150,G,"C  Build piston base (thin square)",8),
 "flange_p1":(110,BL,"Printed flange x2 (under C)",8),"flange_p-1":(110,BL,None,8),
 "col1":(60,MET,"Columns 170.3 mm (go down through A)",8),"col-1":(60,MET,None,8),
 "bottom_plate":(0,G,"A  Build bottom plate (thick, 125x127)",1),
 "cap1":(-35,OR,"Wiper caps + TPU washers (under A)",7),"cap-1":(-35,OR,None,7),
 "switch":(-35,OR,"Switch bracket (under A)",9),
 "flange_g1":(-35,BL,"Printed flange x2 (under A, front/back)",1),"flange_g-1":(-35,BL,None,1),
 "guide1":(-60,MET,"Guide rods 169.8 mm",2),"guide-1":(-60,MET,None,2),
 "carriage":(-90,BL,"Carriage (bearings + brass nut in it)",3),
 "motor_plate":(-130,G,"E  Motor plate (thick, big hole)",5),
 "screw":(-130,MET,"Lead screw 163 mm",6),
 "motor":(-150,(0.15,0.15,0.15),"Prusa Z motor",6),
}
fig=plt.figure(figsize=(12,14),facecolor="white"); ax=fig.add_subplot(projection="3d")
allv=[]; labels=[]
for n,(dz,col,lab,st) in plan.items():
    s=P[n].translate((0,0,dz)); v,t=s.val().tessellate(0.4)
    v=np.array([(p.x,p.y,p.z) for p in v]); m=trimesh.Trimesh(v,t)
    L=np.array([0.4,-0.6,0.7]); L/=np.linalg.norm(L); sh=np.clip(m.face_normals@L,0,1)*0.6+0.4
    ax.add_collection3d(Poly3DCollection(m.triangles,facecolors=np.array(col)[None]*sh[:,None],linewidths=0)); allv.append(v)
    if lab: labels.append((v.mean(0),f"[{st}] {lab}"))
v=np.vstack(allv); c=(v.min(0)+v.max(0))/2; r=(v.max(0)-v.min(0)).max()/2
ax.set_xlim(c[0]-r,c[0]+r); ax.set_ylim(c[1]-r,c[1]+r); ax.set_zlim(c[2]-r,c[2]+r)
ax.view_init(12,-90); ax.set_box_aspect((1,1,1)); ax.axis("off")

labels.sort(key=lambda l:-l[0][2]); zs=np.linspace(v.max(0)[2],v.min(0)[2],len(labels))
for (p,txt),z in zip(labels,zs):
    ax.plot([p[0],95],[p[1],0],[p[2],z],color="#777",lw=0.8)
    ax.text(97,0,z,txt,fontsize=12,va="center")
fig.suptitle("Build bin: how the printed parts stack (pulled apart vertically)\n[n] = assembly step number. Green = printed plates, blue/orange = printed parts, grey = metal",fontsize=13)
ax.set_xlim(c[0]-r*0.6,c[0]+r*1.4)
plt.subplots_adjust(left=-0.1,right=1.0,top=0.95,bottom=0.0)
plt.savefig("build_exploded.png",dpi=90)
