import trimesh, glob, os, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
names = {
 "build_bottom_plate_PETG-CF":("A","BUILD bottom plate","floor of the build bin; drive hangs under it"),
 "feed_bottom_plate_PETG-CF":("B","FEED bottom plate","floor of the feed bin"),
 "build_piston_base_PETG-CF":("C","BUILD piston base","rides on the build columns"),
 "feed_piston_base_PETG-CF":("D","FEED piston base","rides on the feed columns"),
 "motor_plate":("E","Motor plate (x2)","clamps rod bottoms, motor under it"),
 "build_base_gasket_TPU":("F","BUILD base gasket (TPU)","between walls and plate A"),
 "feed_base_gasket_TPU":("G","FEED base gasket (TPU)","between walls and plate B"),
 "build_bore_jig":("H","BUILD bore jig","tool, not part of bed"),
 "feed_bore_jig":("I","FEED bore jig","tool, not part of bed"),
}
rows=[]
for f in sorted(glob.glob("stl/*.stl")):
    k=os.path.basename(f).rsplit("_x",1)[0]
    if k in names: rows.append((names[k],trimesh.load(f)))
rows.sort(key=lambda r:r[0][0])
fig,axs=plt.subplots(3,3,figsize=(15,16))
for ax,((L,t,d),m) in zip(axs.flat,rows):
    e=m.extents; v=m.vertices
    tri=[v[fc][:,:2] for fc,n in zip(m.faces,m.face_normals) if n[2]>0.5]
    ax.add_collection(PolyCollection(tri,facecolor="#7a9",edgecolor="#7a9",linewidth=0.6))
    ax.set_xlim(-90,90); ax.set_ylim(-90,90); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(f"{L}: {t}\n{e[0]:.0f} x {e[1]:.0f} mm, {e[2]:.1f} mm thick",fontsize=13,weight="bold")
    ax.set_xlabel(d,fontsize=11)
fig.suptitle("Which plate is which (all drawn at the same scale, seen from above)",fontsize=16)
plt.tight_layout(rect=(0,0,1,0.96),h_pad=4); plt.savefig("plate_id_sheet.png",dpi=90)
for (L,t,d),m in rows: print(L,t,m.extents.round(1))
