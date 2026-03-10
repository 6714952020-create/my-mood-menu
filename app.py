import streamlit as st
import google.generativeai as genai

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="AI Mood Menu", page_icon="🍲")

# เชื่อมต่อ Gemini API (ใช้ Key เดิมของคุณ)
genai.configure(api_key="AIzaSyBr47arAgSnNI-dwmn6F4dDawCnV37e3J0")

# --- ส่วนที่แก้ไข: ป้องกันปัญหา Model NotFound ---
try:
    # ค้นหาชื่อ Model ที่บัญชีนี้มีสิทธิ์ใช้งานจริง
    available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    # เลือกตัวที่ฉลาดที่สุดที่มี (มักจะเป็น gemini-1.5-flash หรือ gemini-pro)
    model_name = available_models[0] if available_models else 'gemini-pro'
    model = genai.GenerativeModel(model_name)
except Exception as e:
    st.error(f"เกิดข้อผิดพลาดในการเชื่อมต่อ API: {e}")
# ----------------------------------------------

st.title("🍲 AI Mood Menu")
st.subheader("ระบายความรู้สึกออกมา... แล้วเราจะหาของอร่อยปลอบใจ")

# ส่วนรับ Input
user_input = st.text_area("วันนี้เจออะไรมา? รู้สึกยังไงบ้าง?", placeholder="เช่น วันนี้โดนเจ้านายดู่มา เหนื่อยมากเลย...")

if st.button("แนะนำอาหารให้ฉันที"):
    if user_input:
        with st.spinner('กำลังคิดเมนูที่เหมาะกับคุณ...'):
            try:
                prompt = f"ผู้ใช้รู้สึกแบบนี้: '{user_input}' ช่วยแนะนำอาหารไทยหรือนานาชาติ 1 อย่าง เครื่องดื่ม 1 อย่าง และคำคมให้กำลังใจ 1 ประโยค ให้เข้ากับอารมณ์นี้"
                response = model.generate_content(prompt)
                
                st.markdown("---")
                # แสดงผลลัพธ์
                st.write(response.text)
                st.balloons() # เพิ่มลูกเล่นแสดงความยินดี
            except Exception as e:
                st.error(f"AI ทำงานขัดข้อง: {e}")
    else:
        st.error("กรุณาพิมพ์ความรู้สึกก่อนนะ!")