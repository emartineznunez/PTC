import os
import matplotlib.pyplot as plt

FOLDER = "scan/"
if not os.path.exists(FOLDER): FOLDER = "./"
logs = [f for f in os.listdir(FOLDER) if f.endswith(".log")]


data = []
for log in logs:
    angle = int(log.split("-")[-1].split(".")[0])

    with open(FOLDER+log,'r') as asdf: lines = asdf.readlines()
    lines = "".join([l.strip() for l in lines])
    E     = float(lines.split("GINC")[-1].split("HF=")[-1].split("\\")[0])
    data.append( (angle,E) )


data.sort()


xx = [x for (x,y) in data]
yy = [y for (x,y) in data]
plt.plot(xx,yy,'o--')
plt.xlabel("dihedral angle (degrees)")
plt.ylabel("Electronic Energy (hartree)")
plt.show()

