import matplotlib.pyplot as plt
import matplotlib.ticker as plticker
from PIL import Image


img_path = r"C:\Users\mukar\Downloads\Screenshot_13-11-2025_124040_.jpeg"
img = Image.open(img_path)
grid_size = 100
fig, ax = plt.subplots(figsize=(10, 10))
ax.imshow(img)
loc_x = plticker.MultipleLocator(grid_size)
loc_y = plticker.MultipleLocator(grid_size)
ax.xaxis.set_major_locator(loc_x)
ax.yaxis.set_major_locator(loc_y)

ax.grid(which='major', color='red', linestyle='-', linewidth=0.5)
ax.set_xticks([])
ax.set_yticks([])

# --- CLICK EVENT HANDLER ---
def onclick(event):
    if event.xdata is not None and event.ydata is not None:
        x = int(event.xdata)
        y = int(event.ydata)
        print(f"CLICKED → (x={x}, y={y})")

cid = fig.canvas.mpl_connect('button_press_event', onclick)

plt.show()
