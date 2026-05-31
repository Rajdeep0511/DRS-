# CRIC60 DRS Review System

A Python GUI application for cricket Decision Review System (DRS) video analysis using tkinter, OpenCV, and PIL.

## 📋 Quick Start

### Installation

```bash
git clone https://github.com/Rajdeep0511/DRS-.git
cd DRS-
pip install opencv-python pillow imutils
```

### Run

```bash
python raj.py
```

---

## 📁 Project Structure

```
DRS-/
├── raj.py
├── README.md
└── media/
    ├── videos/
    │   └── cricket_video.mp4
    └── images/
        ├── initial.png
        ├── pending.png
        ├── sponsor.png
        ├── out_decision.png
        └── not_out_decision.png
```

---

## ⚙️ Configuration

### Add Video (Line 8 in raj.py)

```python
stream = cv2.VideoCapture("media/videos/cricket_video.mp4")
```

### Add Images

**Line 64** - Initial frame:
```python
cv_img = cv2.cvtColor(cv2.imread("media/images/initial.png"), cv2.COLOR_BGR2RGB)
```

**Line 27** - Decision pending:
```python
frame = cv2.cvtColor(cv2.imread("media/images/pending.png"), cv2.COLOR_BGR2RGB)
```

**Line 34** - Sponsor logo:
```python
frame = cv2.cvtColor(cv2.imread("media/images/sponsor.png"), cv2.COLOR_BGR2RGB)
```

**Lines 42-44** - Decision images:
```python
if(decision == "out"):
    decisionImg = "media/images/out_decision.png"
else:
    decisionImg = "media/images/not_out_decision.png"
```

---

## 🎮 Controls

| Button | Action |
|---|---|
| **<< Previous (fast)** | Jump back 25 frames |
| **<< Previous (slow)** | Jump back 2 frames |
| **Next (slow) >>** | Jump forward 2 frames |
| **Next (fast) >>** | Jump forward 25 frames |
| **Give Out** | Mark player OUT |
| **Give Not Out** | Mark player NOT OUT |

---

## 🛠️ Technologies

### PIL (Pillow)
Converts video frames to display-ready images:
```python
PIL.Image.fromarray(cv2_frame)           # NumPy array → PIL Image
PIL.ImageTk.PhotoImage(image=pil_image)  # PIL → Tkinter display
```

### OpenCV (cv2)
Handles video and image processing:
```python
cv2.VideoCapture(video_path)                    # Open video
stream.get(cv2.CAP_PROP_POS_FRAMES)             # Get frame position
stream.set(cv2.CAP_PROP_POS_FRAMES, frame_num)  # Set frame position
cv2.imread(image_path)                          # Load images
cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)          # Convert color space
```

**Note:** OpenCV uses BGR format; convert to RGB for PIL/Tkinter

---

## 📸 Image Requirements

- **Dimensions:** 690 x 400 pixels
- **Format:** PNG or JPG
- **Types:** initial, pending, sponsor, out_decision, not_out_decision

---

## 🐛 Troubleshooting

| Issue | Solution |
|---|---|
| `ModuleNotFoundError: cv2` | `pip install opencv-python` |
| `ModuleNotFoundError: PIL` | `pip install pillow` |
| Video not found | Check file path and format (MP4/AVI/MOV/MKV) |
| Images not displaying | Verify paths and dimensions match 690x400 |
| `tkinter` not found | `pip install tk` (Windows) or `apt-get install python3-tk` (Linux) |

---

## 📞 Author

**Rajdeep0511** - [GitHub](https://github.com/Rajdeep0511)
