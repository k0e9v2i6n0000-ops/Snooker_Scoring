# Snooker Tool Roadmap

## ✅ Completed
- Perspective warp of table (first frame corner selection)
- Warping function (`warp_frame`) to transform any frame

---

## 🔜 Next Steps
1. Test HSV color space vs grayscale detection for balls
2. Fine-tune HSV color ranges for each snooker ball (lighting-specific)
3. Find timestamps where balls are not moving (stable frames for analysis)
4. Detect balls hidden behind others (partial circle / contour detection) ← later milestone

---

## 📊 Accuracy Testing
- Select multiple frames from snooker videos
- Measure detection accuracy (ball positions & colors)
- Adjust parameters until reliable results across frames

---

## 💡 Future Ideas
- Automate corner detection (remove manual clicks)
- Track cue ball path
- Build scoring overlay (update in real-time)
- Handle camera angle differences & scaling for correct ball size