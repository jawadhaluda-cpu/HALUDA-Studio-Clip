import os
import sys
import torch

sys.path.append(os.path.abspath("tools/identity-trainer"))

def main():
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    os.makedirs("assets/training_photos", exist_ok=True)
    os.makedirs("outputs/trained_models", exist_ok=True)
    print(f"تم تفعيل محرك تدريب الهوية بنجاح على وضع: {device}")
    print("ضع من 10 إلى 20 صورة واضحة للشخصية داخل مجلد: assets/training_photos")

if __name__ == "__main__":
    main()
