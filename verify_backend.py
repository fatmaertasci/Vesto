import sys
import os

# Backend dizinini yola ekle
backend_path = os.path.join(os.getcwd(), "backend")
if backend_path not in sys.path:
    sys.path.append(backend_path)

print("--- Vesto Sistem Dogrulama ---")

modules = [
    ("Ayarlar", "app.core.config"),
    ("Modeller", "app.models.all_models"),
    ("AI Servisi", "app.services.ai_service"),
    ("Stil Motoru", "app.services.style_engine"),
    ("FastAPI Ana Uygulama", "app.main")
]

for name, mod in modules:
    try:
        __import__(mod)
        print(f"[TAMAM] {name} yuklendi.")
    except ImportError as e:
        print(f"[HATA] {name} eksik: {e}")
    except Exception as e:
        print(f"[HATA] {name} beklenmeyen hata: {e}")

print("\nDogrulama tamamlandi.")