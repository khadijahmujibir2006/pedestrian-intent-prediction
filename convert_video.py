import cv2
import os

# ✅ Correct path based on your folder structure
image_folder = 'images/images/train'
video_name = 'video.mp4'

# ✅ Get all images (jpg + png)
images = sorted([
    img for img in os.listdir(image_folder)
    if img.endswith(".jpg") or img.endswith(".png")
])

# ✅ Debug: check how many images found
print("Images found:", len(images))

# ❌ If no images, stop program
if len(images) == 0:
    print("❌ No images found. Check folder path!")
    exit()

# ✅ Read first image to get size
first_frame_path = os.path.join(image_folder, images[0])
frame = cv2.imread(first_frame_path)

# Safety check
if frame is None:
    print("❌ Error reading first image!")
    exit()

height, width, layers = frame.shape

# ✅ Create video writer
video = cv2.VideoWriter(
    video_name,
    cv2.VideoWriter_fourcc(*'mp4v'),
    10,   # FPS
    (width, height)
)

# ✅ Write frames into video
for image in images:
    img_path = os.path.join(image_folder, image)
    frame = cv2.imread(img_path)

    if frame is not None:
        video.write(frame)
    else:
        print(f"⚠️ Skipping corrupted image: {image}")

# ✅ Release video
video.release()

print("🎉 Video created successfully!")