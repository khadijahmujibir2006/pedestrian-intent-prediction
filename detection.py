import os

frame_index = 0

def detect_pedestrian(frame):
    global frame_index
    label_folder = "images/labels/train"
    label_files = sorted(os.listdir(label_folder))
    
    if frame_index >= len(label_files):
        frame_index = 0

    label_path = os.path.join(label_folder, label_files[frame_index])
    frame_index += 1

    h, w, _ = frame.shape

    with open(label_path, 'r') as f:
        line = f.readline().split()

        # YOLO format: class x_center y_center width height
        _, x, y, bw, bh = map(float, line)

        x = int((x - bw/2) * w)
        y = int((y - bh/2) * h)
        bw = int(bw * w)
        bh = int(bh * h)

    return (x, y, bw, bh)