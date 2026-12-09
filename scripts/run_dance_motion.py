import os
import sys
import torch

sys.path.append(os.path.abspath("tools/dance-motion"))

def main():
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    os.makedirs("assets/characters", exist_ok=True)
    os.makedirs("assets/dance_refs", exist_ok=True)
    os.makedirs("outputs/dance_videos", exist_ok=True)
    print(f"تم تفعيل محرك نقل حركة الرقص بنجاح على وضع: {device}")
    print("ضع صورة شخصيتك في: assets/characters وفيديو الرقص المرجعي في: assets/dance_refs")

if __name__ == "__main__":
    main()
