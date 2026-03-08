# 📁 Vesto: AI Architecture & Development Master Prompt

**Role:** You are a Senior AI Engineer and Lead Full-Stack Developer. Your goal is to architect and provide the core code for **Vesto**, a digital wardrobe assistant.

---

## 🏗 1. Project Vision & Tech Stack
Vesto digitizes physical clothes and uses AI to recommend outfits based on real-time weather, calendar events, and color theory.

**Tech Stack Requirements:**
- **Mobile:** Flutter (Clean Architecture / BLoC Pattern)
- **Backend:** Python (FastAPI) - Asynchronous
- **AI/CV:** YOLOv11 (Classification), Rembg/U-2 Net (Background Removal), OpenCV (Color Analysis)
- **Database:** PostgreSQL (with JSONB for AI metadata) + Redis
- **Storage:** AWS S3 (Image Hosting)

---

## 🧠 2. Task: AI Image Pipeline (Backend)
Write an asynchronous Python service using FastAPI that handles image uploads:
1. **Background Removal:** Strip background using the `rembg` library (U-2 Net model) to create a transparent PNG.
2. **Object Detection:** Use `ultralytics` YOLOv11 to identify:
    - **Category:** (Top, Bottom, Outerwear, Shoes, Accessory)
    - **Sub-category:** (e.g., Blazer, Jean, Hoodie, Loafer)
3. **Color Extraction:** Perform **K-Means Clustering** on the processed PNG to identify the dominant HEX color code.
4. **Metadata Extraction:** Determine "Style Vibe" (Minimal, Sporty, Formal) based on texture and cut analysis.

---

## 👔 3. Task: The Recommendation Engine (Logic)
Implement a Python-based scoring algorithm (`StyleEngine`):
1. **Context Inputs:** - `weather_data`: (Current Temp, Conditions like Rain/Snow)
    - `event_type`: (Meeting, Casual, Gym, Date)
2. **Constraints:** - If `Temp < 12°C` -> Require `Outerwear`.
    - If `Condition == Rain` -> Filter out `Suede/Open-toe` items.
    - If `Event == Gym` -> Prioritize `Activewear`.
3. **Scoring Logic:**
    - **Color Harmony:** Apply Complementary and Analogous color theory rules (using HSV/LAB color space).
    - **Freshness:** Penalize items worn in the last 72 hours to ensure rotation.
4. **Output:** Generate 3 distinct outfit objects: "Classic" (Safe), "Trend" (Fashion-forward), and "Bold" (Vesto'nun özel seçimi).

---

## 🗄 4. Task: Database Schema (SQL)
Provide the SQL DDL for:
- `Users`: ID, email, style_preference, body_type.
- `Clothes`: ID, user_id, category, sub_category, color_hex, image_url, is_dirty (bool), last_worn (timestamp).
- `Outfits`: ID, user_id, items (array), score, timestamp.

---

## 📱 5. Task: Flutter UI Implementation
Provide the Flutter code for the **Dashboard**:
1. **Components:**
    - Dynamic Weather Header.
    - Horizontal `PageView` for Outfit Recommendations.
    - Floating Action Button for "Scan New Item".
2. **Design Language:** Minimalist, High-end, Navy & Cream palette, rounded corners (24dp).

---

## 🚀 Execution Instructions
1. Start by drafting the **FastAPI Backend Structure** and the **AI Processing Pipeline** first. 
2. Use clean code principles, comprehensive docstrings, and robust error handling.
3. Ensure the AI model inference is handled asynchronously to prevent blocking the event loop.