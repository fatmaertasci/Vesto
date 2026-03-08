import io
import asyncio
from PIL import Image
from rembg import remove
from ultralytics import YOLO
import numpy as np
import cv2
from sklearn.cluster import KMeans
from collections import Counter
from app.core.config import settings

# YOLO modelini global olarak yükleyelim, böylece her istekte tekrar yüklenmez
# Model dosyası yoksa indirmeye çalışacaktır.
try:
    model = YOLO(settings.YOLO_MODEL_PATH)
except Exception as e:
    print(f"Warning: YOLO model could not be loaded: {e}. Classification will be mocked or failed.")
    model = None

class AIService:
    @staticmethod
    async def remove_background(image_bytes: bytes) -> bytes:
        """
        Rembg kullanarak resmin arka planını temizler.
        """
        # Rembg işlemi CPU yoğun olabilir, bu yüzden thread pool içinde çalıştırılması gerekebilir.
        # Basitlik için şimdilik direkt çağırıyoruz, ancak production'da run_in_executor kullanılmalı.
        loop = asyncio.get_event_loop()
        output_data = await loop.run_in_executor(None, remove, image_bytes)
        return output_data

    @staticmethod
    async def classify_image(image: Image.Image):
        """
        YOLOv11 kullanarak kıyafet türünü sınıflandırır.
        """
        if not model:
            return {"category": "Unknown", "sub_category": "Unknown", "confidence": 0.0}
        
        # Resmi YOLO formatına uygun hale getirelim (gerekirse)
        # YOLO doğrudan PIL image kabul eder.
        results = model(image)
        
        # En yüksek olasılıklı sınıfı alalım
        if results and results[0].probs:
            probs = results[0].probs
            top1_index = probs.top1
            top1_conf = probs.top1conf.item()
            label = results[0].names[top1_index]
            
            # Label formatı beklendiği gibi "Category_Subcategory" şeklinde olabilir
            # Örnek: "Top_Tshirt" veya sadece "Tshirt"
            # Burada basit bir split mantığı kuralım veya mapping yapalım.
            # Improved Mapping Logic
            label_lower = label.lower()
            
            if any(x in label_lower for x in ["jean", "skirt", "pant", "trouser", "short", "legging"]):
                category = "Bottom"
            elif any(x in label_lower for x in ["shoe", "boot", "sneaker", "sandal", "heel", "loafer"]):
                category = "Shoes"
            elif any(x in label_lower for x in ["coat", "jacket", "vest", "blazer", "parka", "cardigan"]):
                category = "Outerwear"
            elif any(x in label_lower for x in ["shirt", "jersey", "sweater", "hoodie", "top", "blouse", "t-shirt", "tank"]):
                category = "Top"
            else:
                # Default fallback
                category = "Top"
            
            sub_category = label
            
            return {
                "category": category,
                "sub_category": sub_category,
                "confidence": top1_conf
            }
        
        return {"category": "Unknown", "sub_category": "Unknown", "confidence": 0.0}

    @staticmethod
    async def extract_dominant_color(image_bytes: bytes) -> str:
        """
        OpenCV ve K-Means kullanarak resmin baskın rengini (HEX) bulur.
        Sadece kıyafetin olduğu (transparent olmayan) kısımları dikkate alır.
        """
        # Bytes'ı numpy array'e çevir
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_UNCHANGED) # Alpha kanalını oku

        # Alpha kanalı varsa maskele
        if img.shape[2] == 4:
            alpha_channel = img[:, :, 3]
            mask = alpha_channel > 0 # Tamamen şeffaf olmayan yerler
            pixels = img[mask][:, :3] # Sadece RGB kanalları
        else:
            pixels = img.reshape(-1, 3)

        if len(pixels) == 0:
            return "#000000" # Fallback

        # K-Means Kümeleme (1 dominant renk için)
        kmeans = KMeans(n_clusters=1, n_init=10)
        kmeans.fit(pixels)
        
        dominant_color = kmeans.cluster_centers_[0].astype(int)
        
        # RGB to HEX
        # OpenCV BGR okur, ama biz array slicing ile RGB almış olabiliriz. 
        # cv2.imdecode BGR okur. Maskeleme sonrası B, G, R sırasında.
        # Hex formatı #RRGGBB
        b, g, r = dominant_color
        hex_color = "#{:02x}{:02x}{:02x}".format(r, g, b)
        
        return hex_color

    @staticmethod
    async def process_image_pipeline(file_content: bytes):
        """
        Tüm pipeline'ı sırayla çalıştırır.
        1. Background Removal
        2. Classification (Orijinal resim üzerinde de yapılabilir, ama temizlenmiş üzerinde daha iyi olabilir)
        3. Color Extraction
        """
        # 1. Background Removal
        processed_image_bytes = await AIService.remove_background(file_content)
        
        # Bytes'ı PIL Image'a çevir (Sınıflandırma için)
        processed_image = Image.open(io.BytesIO(processed_image_bytes))
        
        # 2. Classification
        classification_result = await AIService.classify_image(processed_image)
        
        # 3. Color Extraction
        hex_color = await AIService.extract_dominant_color(processed_image_bytes)
        
        return {
            "processed_image": processed_image_bytes,
            "classification": classification_result,
            "color": hex_color
        }
