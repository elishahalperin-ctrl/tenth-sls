import sys; sys.argv=["x"]
import numpy as np, cadquery as cq, trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import check_fit as C, bin_prints as B
F, _ = C.fixed("build"); M = C.moving("build", -15)
fig = plt.figure(figsize=(8, 10), facecolor="white"); ax = fig.add_subplot(projection="3d")
allp = []
for d, col in ((F, (0.55, 0.55, 0.6)), (M, (0.3, 0.55, 0.85))):
    for n, s in d.items():
        c = (0.25,0.25,0.27) if "plate" in n and "motor" not in n or "piston" in n else ((0.82,0.82,0.86) if n[:3] in ("gui","col","scr") else ((0.1,0.1,0.1) if n=="motor" else col))
        v, t = s.val().tessellate(0.3); v = np.array([(p.x, p.y, p.z) for p in v]); m = trimesh.Trimesh(v, t)
        L = np.array([0.4,-0.6,0.7]); L/=np.linalg.norm(L); sh = np.clip(m.face_normals@L,0,1)*0.6+0.4
        ax.add_collection3d(Poly3DCollection(m.triangles, facecolors=np.array(c)[None]*sh[:,None], linewidths=0)); allp.append(v)
v = np.vstack(allp); c = (v.min(0)+v.max(0))/2; r = (v.max(0)-v.min(0)).max()/2
ax.set_xlim(c[0]-r,c[0]+r); ax.set_ylim(c[1]-r,c[1]+r); ax.set_zlim(c[2]-r,c[2]+r); ax.view_init(18,-60); ax.set_box_aspect((1,1,1)); ax.axis("off")
ax.set_title("Build bin Z drive at home (blue = moves)"); plt.tight_layout(); plt.savefig("build_z_drive_assembly.png", dpi=110)
