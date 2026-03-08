from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import random

# Basit bir renk uyumu sözlüğü (Mock implementation)
# Gerçek hayatta daha karmaşık bir renk teorisi algoritması gerekir.
COLOR_HARMONY = {
    "Navy": ["Cream", "White", "Grey", "Beige"],
    "Black": ["White", "Grey", "Red", "Blue"],
    "White": ["Black", "Navy", "Blue", "Beige"],
    "Beige": ["Navy", "Brown", "Green", "White"]
}

class StyleEngine:
    def __init__(self, clothes: List[Dict[str, Any]]):
        """
        :param clothes: Kullanıcının dolabındaki tüm kıyafetler (List of Dictionaries/Objects)
        """
        self.clothes = clothes

    def filter_by_weather(self, clothes: List[Dict], weather_data: Dict[str, Any]) -> List[Dict]:
        """
        Hava durumuna göre kıyafetleri filtreler.
        """
        temp = weather_data.get("temp", 20)
        condition = weather_data.get("condition", "Clear")
        
        filtered = []
        for item in clothes:
            # Örnek kural: Yağmur varsa süet ve açık ayakkabıları ele
            if condition == "Rain":
                if item.get("material") == "Suede" or item.get("sub_category") == "Open-toe":
                    continue
            
            # Sıcaklık kontrolü (Basitleştirilmiş)
            # Burada kıyafetlerin 'warmth_level' gibi bir özelliği olduğunu varsayıyoruz
            # veya kategori bazlı filtreleme yapıyoruz.
            if temp < 12 and item.get("category") == "Shorts":
                continue
                
            filtered.append(item)
            
        return filtered

    def filter_by_event(self, clothes: List[Dict], event_type: str) -> List[Dict]:
        """
        Etkinlik türüne göre filtreler.
        """
        filtered = []
        for item in clothes:
            # Gym -> Activewear
            if event_type == "Gym" and item.get("style") != "Activewear":
                continue
            
            # Meeting -> Casual veya Formal (Exclude Activewear, Lounge)
            if event_type == "Meeting" and item.get("style") in ["Activewear", "Lounge"]:
                continue
                
            filtered.append(item)
        return filtered

    def calculate_score(self, outfit: Dict[str, Any]) -> float:
        """
        Bir kombinin skorunu hesaplar.
        Parametreler: Renk uyumu, tazelik (son giyilme), vb.
        """
        score = 0.0
        
        # 1. Renk Uyumu
        top_color = outfit.get("top", {}).get("color", "Unknown")
        bottom_color = outfit.get("bottom", {}).get("color", "Unknown")
        
        if bottom_color in COLOR_HARMONY.get(top_color, []):
            score += 50
        elif top_color == bottom_color: # Monokrom
            score += 40
        else:
            score += 20 # Çatışma riski
            
        # 2. Freshness (Tazelik)
        # Eğer parçalar son 72 saatte giyilmişse ceza puanı
        now = datetime.now()
        for part in ["top", "bottom", "shoes", "outerwear"]:
            item = outfit.get(part)
            if item and item.get("last_worn"):
                last_worn = item.get("last_worn")
                if isinstance(last_worn, str):
                    last_worn = datetime.fromisoformat(last_worn)
                
                if now - last_worn < timedelta(hours=72):
                    score -= 30
                    
        return score

    async def generate_outfits(self, weather_data: Dict[str, Any], event_type: str) -> Dict[str, Any]:
        """
        3 farklı tipte kombin önerisi oluşturur: Classic, Trend, Bold.
        """
        # 1. Temel Filtreleme
        available_clothes = self.filter_by_weather(self.clothes, weather_data)
        available_clothes = self.filter_by_event(available_clothes, event_type)
        
        # Kategorilere ayır
        tops = [c for c in available_clothes if c.get("category") == "Top"]
        bottoms = [c for c in available_clothes if c.get("category") == "Bottom"]
        shoes = [c for c in available_clothes if c.get("category") == "Shoes"]
        outerwear = [c for c in available_clothes if c.get("category") == "Outerwear"]
        
        # Eğer yeterli kıyafet yoksa boş dön veya hata fırlat
        if not tops or not bottoms:
            return {"error": "Not enough clothes to generate outfits."}

        # 2. Kombinasyon ve Skorlama
        # Basit bir random + scoring yaklaşımı
        # Gerçekte daha kapsamlı bir arama algoritması gerekir (örn. Genetic Algorithm)
        
        candidates = []
        for _ in range(20): # 20 rastgele kombin dene
            top = random.choice(tops)
            bottom = random.choice(bottoms)
            shoe = random.choice(shoes) if shoes else None
            outer = None
            
            # Kış şartı: < 12C ise Outerwear zorunlu
            if weather_data.get("temp", 20) < 12:
                if outerwear:
                    outer = random.choice(outerwear)
                else: 
                    continue # Outerwear yoksa bu kombini geç
            
            outfit = {
                "top": top,
                "bottom": bottom,
                "shoes": shoe,
                "outerwear": outer
            }
            
            score = self.calculate_score(outfit)
            candidates.append({"outfit": outfit, "score": score})
            
        # Skorlara göre sırala
        candidates.sort(key=lambda x: x["score"], reverse=True)
        
        # 3. Seçim (Classic=Safe, Trend=New/High Score, Bold=Unexpected)
        # Şimdilik basitçe top 3'ü farklı kategorilere atayalım
        
        result = {
            "classic": candidates[0]["outfit"] if len(candidates) > 0 else None,
            "trend": candidates[1]["outfit"] if len(candidates) > 1 else None,
            "bold": candidates[-1]["outfit"] if len(candidates) > 2 else candidates[0]["outfit"] if candidates else None
        }
        
        return result
