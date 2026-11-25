import glob, os, numpy as np, trimesh, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def draw(ax, m, col):
    L = np.array([0.4, -0.6, 0.7]); L /= np.linalg.norm(L)
    sh = np.clip(m.face_normals @ L, 0, 1) * 0.65 + 0.35
    fc = np.array(col)[None, :] * sh[:, None]
    ax.add_collection3d(Poly3DCollection(m.triangles, facecolors=fc, linewidths=0))
    b = m.bounds; c = b.mean(0); r = (b[1] - b[0]).max() / 2
    ax.set_xlim(c[0]-r, c[0]+r); ax.set_ylim(c[1]-r, c[1]+r); ax.set_zlim(c[2]-r, c[2]+r)
    ax.view_init(28, -55); ax.set_box_aspect((1, 1, 1)); ax.axis("off")
cols = {"TPU": (0.85, 0.35, 0.2), "PETG-CF": (0.25, 0.25, 0.27), "jig": (0.95, 0.6, 0.15)}
files = sorted(glob.glob("stl/*.stl")); n = len(files); cw = 5
fig = plt.figure(figsize=(cw * 3.2, ((n + cw - 1) // cw) * 3.4), facecolor="white")
for i, f in enumerate(files):
    nm = os.path.basename(f)[:-4]
    col = next((v for k, v in cols.items() if k in nm), (0.3, 0.55, 0.85))
    ax = fig.add_subplot((n + cw - 1) // cw, cw, i + 1, projection="3d"); draw(ax, trimesh.load(f), col)
    ax.set_title(nm.replace("_", " "), fontsize=9)
plt.tight_layout(); plt.savefig("parts_sheet.png", dpi=110)
a = trimesh.load("build_bin_z_drive_home.step") if False else None
