import os
import sys
import torch

sys.path.append(os.path.abspath("tools/face-identity-lock"))

def main():
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    os.makedirs("assets/characters", exist_ok=True)
    os.makedirs("outputs/face_locked", exist_ok=True)
    print(f"تم تفعيل محرك معالج أبل بنجاح على وضع: {device}")
    print("ضع صورة الشخصية المرجعية داخل مجلد: assets/characters")

if __name__ == "__main__":
    main()
