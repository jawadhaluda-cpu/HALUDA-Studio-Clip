import os
import sys
import torch

sys.path.append(os.path.abspath("tools/lip-sync"))

def main():
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    os.makedirs("assets/raw_videos", exist_ok=True)
    os.makedirs("assets/audio", exist_ok=True)
    os.makedirs("outputs/lip_synced", exist_ok=True)
    print(f"تم تفعيل محرك تطابق حركة الشفاه بنجاح على وضع: {device}")
    print("ضع الفيديو في: assets/raw_videos والصوت في: assets/audio")

if __name__ == "__main__":
    main()
