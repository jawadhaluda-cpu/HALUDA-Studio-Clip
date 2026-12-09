import os
import sys
import torch

sys.path.append(os.path.abspath("tools/video-enhancer"))

def main():
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    os.makedirs("outputs/lip_synced", exist_ok=True)
    os.makedirs("outputs/final_enhanced", exist_ok=True)
    print(f"تم تفعيل محرك تحسين جودة الفيديو والوجوه بنجاح على وضع: {device}")
    print("سيتم استلام المشاهد من: outputs/lip_synced وحفظ النتيجة النهائية في: outputs/final_enhanced")

if __name__ == "__main__":
    main()
