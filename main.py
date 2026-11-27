import os
import shutil


source = "entry.png"
destination = os.environ["MAKEFUN_OUTPUT_DIR"]

os.makedirs(destination, exist_ok=True)
shutil.copyfile(source, os.path.join(destination, "entry.png"))
