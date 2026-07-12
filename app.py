import streamlit as st
import streamlit.components.v1 as components

# --- 1. ตั้งค่าหน้าเว็บ (Page Config) ---
st.set_page_config(page_title="RIIZE Secret Concert", page_icon="🎫", layout="centered")

# --- 2. สร้างระบบความจำให้แอป (Session State) ---
if 'step' not in st.session_state:
    st.session_state.step = 1

def next_step():
    st.session_state.step += 1

# --- 3. ตั้งค่า CSS เพื่อดึงฟอนต์ Kanit มาใช้กับทุกส่วน ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Kanit:wght@300;400;500;600&display=swap');
    
    /* บังคับใช้ฟอนต์ Kanit กับข้อความทั้งหมดใน Streamlit */
    html, body, [class*="css"], [class*="st-"], p, h1, h2, h3, h4, h5, h6, span, div, button, input, label {
        font-family: 'Kanit', sans-serif !important;
    }
    
    .title-text {
        text-align: center;
        color: #FF69B4;
    }
    .sub-text {
        text-align: center;
        font-size: 18px;
        color: #555555;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# ด่านที่ 1: The Gateway
# ==========================================
if st.session_state.step == 1:
    st.markdown("<h1 class='title-text'>🎸 Welcome to RIIZE Secret Concert 🎸</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub-text'>คอนเสิร์ตลับสุดเอ็กซ์คลูซีฟสำหรับ VVIP เท่านั้น</p>", unsafe_allow_html=True)
    
    st.write("---")
    name_input = st.text_input("กรุณากรอกชื่อผู้รับสิทธิ์ VIP:")
    
    if name_input:
        if name_input.strip().lower() in ["มีน", "meen"]:
            st.success("ยินดีต้อนรับ VVIP น้องมีน! ตรวจสอบสิทธิ์เรียบร้อย")
            st.button("เข้าสู่ระบบกดบัตร", on_click=next_step)
        else:
            st.error("ขออภัย คุณไม่ใช่ผู้รับสิทธิ์ VVIP ของงานนี้")

# ==========================================
# ด่านที่ 2: Fan Check
# ==========================================
elif st.session_state.step == 2:
    st.markdown("<h2 class='title-text'>🕵️‍♀️ ระบบยืนยันตัวตน (Fan Check)</h2>", unsafe_allow_html=True)
    st.write("โปรดพิสูจน์ความเป็น BRIIZE ตัวจริงของคุณโดยตอบคำถาม 3 ข้อนี้ให้ถูกต้องทั้งหมด!")
    
    q1 = st.radio("1. เพลงเดบิวต์ของวง RIIZE คือเพลงอะไร?", 
                  ["เลือกคำตอบ...", "Talk Saxy", "Get A Guitar", "Love 119", "Boom Boom Bass"])
    q2 = st.radio("2. ใครคือเมมเบอร์ชาวต่างชาติของวง RIIZE?", 
                  ["เลือกคำตอบ...", "ซองชาน (Sungchan)", "อึนซอก (Eunseok)", "โชทาโร่ (Shotaro)", "โซฮี (Sohee)"])
    q3 = st.radio("3. เมนของคุณหนาวคือใคร?", 
                  ["เลือกคำตอบ...", "แอนตัน (Anton)", "ซองชาน (Sungchan)", "วอนบิน (Wonbin)", "ซึงฮัน (Seunghan)"])

    if q1 != "เลือกคำตอบ..." and q2 != "เลือกคำตอบ..." and q3 != "เลือกคำตอบ...":
        if q1 == "Get A Guitar" and q2 == "โชทาโร่ (Shotaro)" and q3 == "วอนบิน (Wonbin)":
            st.success("ถูกต้อง! คุณคือ BRIIZE ตัวจริง 🎉")
            st.button("เข้าสู่ฮอลล์คอนเสิร์ต", on_click=next_step)
        else:
            st.error("ลองตอบใหม่ดูอีกทีนะ!")

# ==========================================
# ด่านที่ 3: Soundcheck
# ==========================================
elif st.session_state.step == 3:
    st.markdown("<h2 class='title-text'>🎛️ Soundcheck</h2>", unsafe_allow_html=True)
    st.write("ยินดีต้อนรับเข้าสู่ฮอลล์! ตอนนี้ศิลปินกำลังซาวด์เช็กอยู่เบื้องหลังเวที แต่ระบบเสียงดูเหมือนจะยังไม่เข้าที่...")
    st.info("💡 **คำใบ้:** โปรดปรับระดับความถี่ของเสียงให้ตรงกับ 'รหัสแห่งจุดเริ่มต้นของเรา' (วันและเดือนที่เราทำความรู้จักกัน)")
    
    freq = st.slider("ระดับความถี่เสียง", 0, 100, 0)
    
    if freq == 66:
        st.success("ระบบเสียงสมบูรณ์! คุณได้รับสิทธิ์สุ่มเป็น Lucky แฟน พร้อมดำเนินการต่อเพื่อลุ้นรับสิทธิ์หรือไม่?")
        st.button("ดำเนินการต่อ", on_click=next_step)

# ==========================================
# ด่านที่ 4: Lucky Fan
# ==========================================
elif st.session_state.step == 4:
    st.markdown("<h2 class='title-text'>🎁 Lucky แฟน (กล่องความทรงจำ)</h2>", unsafe_allow_html=True)
    st.write("🎉 ยินดีด้วย! คุณคือ Lucky แฟน ผู้โชคดีเพียงหนึ่งเดียวที่จะได้ขึ้นไปเจอศิลปินบนเวที!")
    st.write("แต่ก่อนจะขึ้นไป ศิลปินมีคำถามอยากทดสอบว่าคุณจำเรื่องราวของเราได้ไหม")

    ans1 = st.text_input("1. สถานที่แรกที่ไปเจอคุณหนาวเมนวอนบิน เพื่อนในทวิตเตอร์คนนั้นของคุณคือที่ไหน?")
    ans2 = st.text_input("2. ภาพยนตร์ที่ไปดูด้วยกันเพื่อเพิ่มความสนิทสนมคือเรื่องอะไร?")

    if ans1 and ans2:
        a1_check = ans1.replace(" ", "").lower()
        a2_check = ans2.replace(" ", "").lower()
        
        check_1 = "terminal21" in a1_check or "เทอร์มินอล21" in a1_check or "เทอร์มินอล" in a1_check
        check_2 = "toystory" in a2_check or "ทอยสตอรี่" in a2_check
        
        if check_1 and check_2:
            st.success("เก่งมากเลยค่ะ! ไปกันต่อนะ")
            st.button("เดินขึ้นเวที", on_click=next_step)
        else:
            st.error("อ๊ะ ยังไม่เป๊ะ ลองนึกดูดีๆ น้า (ใบ้: สถานที่เป็นห้างแถวอโศก ส่วนหนังเป็นแอนิเมชันของเล่น)")

# ==========================================
# ด่านที่ 5: Main Stage
# ==========================================
elif st.session_state.step == 5:
    st.markdown("<h2 class='title-text'>💡 Main Stage</h2>", unsafe_allow_html=True)
    st.write("เวทียังมืดอยู่เลย โปรดเปิดสวิตช์ไฟสปอตไลต์เพื่อเริ่มการแสดง")
    
    col1, col2, col3 = st.columns(3)
    l1 = col1.checkbox("เปิดไฟดวงที่ 1")
    l2 = col2.checkbox("เปิดไฟดวงที่ 2")
    l3 = col3.checkbox("เปิดไฟดวงที่ 3")

    if l1 and l2 and l3:
        st.markdown("<h2 style='text-align: center; color: #FFD700;'>🌟 เซอร์ไพรส์! 🌟</h2>", unsafe_allow_html=True)
        st.markdown("<h3 style='text-align: center;'>ศิลปินบนเวทีไม่ใช่ RIIZE แต่เป็น 'คุณหนาว' เอง!</h3>", unsafe_allow_html=True)
        
        st.write("---")
        st.write("พร้อมจะเข้าสู่ช่วงโชว์สุดท้ายของคอนเสิร์ตนี้หรือยัง?")
        st.write("---")
        
        st.button("เข้าสู่ช่วง Encore", on_click=next_step)

# ==========================================
# ด่านที่ 6: Encore (วิดีโอ & ดอกไม้แทนใจ & ขอเป็นแฟน)
# ==========================================
elif st.session_state.step == 6:
    st.markdown("<h2 class='title-text'>🎬 Encore</h2>", unsafe_allow_html=True)
    
    # ลิงก์คลิปวิดีโอของคุณหนาว
    video_url = "https://github.com/nowhyunlee/nongMeenonly/raw/refs/heads/main/805564644.391194.mp4" 
    
    html_code = f"""
    <!-- โหลดฟอนต์ Kanit สำหรับหน้าต่างพิเศษนี้โดยเฉพาะ -->
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Kanit:wght@300;400;500;600&display=swap');
        * {{
            font-family: 'Kanit', sans-serif !important;
        }}
    </style>

    <div style="text-align: center; color: #333;">
        
        <!-- ส่วนที่ 1: วิดีโอ -->
        <div id="videoContainer">
            <video id="giftVideo" width="100%" controls>
                <source src="{video_url}" type="video/mp4">
                เบราว์เซอร์ของคุณไม่รองรับการเล่นวิดีโอ
            </video>
            
            <!-- เพิ่มปุ่มกดไปต่อด้วยตัวเอง ป้องกันระบบไม่เด้งอัตโนมัติ -->
            <div style="margin-top: 15px;">
                <button id="manualNextBtn" style="padding: 10px 20px; font-size: 16px; background-color: #FFC0CB; color: #333; border: none; border-radius: 10px; cursor: pointer;">
                    ถ้าดูคลิปจบแล้ว กดตรงนี้เพื่อไปต่อได้เลยนะคะ ✨
                </button>
            </div>
        </div>
        
        <!-- ส่วนที่ 2: ความหมายของดอกไม้ (ซ่อนไว้จนกว่าจะกดปุ่มหรือวิดีโอจบ) -->
        <div id="flowerContent" style="display: none; margin-top: 20px; text-align: left; padding: 20px; background-color: #fff0f5; border-radius: 15px;">
            <p style="font-size: 18px; font-weight: 500;">แอบซุ่มปลูกดอกไม้พวกนี้มา จริง ๆ น้องมีนรู้อยู่แล้วว่าเค้าปลูกให้ แต่เด็ก ๆ ยังไม่โตเลยช่วยปลูกด้วยกันต่อหน่อยนะคะ🪴✨</p>
            
            <p style="font-size: 16px;">🍀 <b>โคลเวอร์ (Clover): ตัวแทนของความโชคดี</b><br>
            เค้าว่ากันว่าเจอโคลเวอร์ 4 แฉกแล้วจะโชคดี แต่เค้าว่าเค้าโชคดีกว่าตั้งเยอะ ที่ได้มารู้จักกับน้องมีน</p>
            
            <p style="font-size: 16px;">🤍 <b>ยิปโซฟิลล่า (Gypsophila): ตัวแทนของความจริงใจ</b><br>
            ดอกจิ๋ว ๆ น่ารักปุ๊กปิ๊กเหมือนน้องมีนเลย เป็นความสดใสที่เข้ามาทำให้ทุกวันของเค้ามีแต่รอยยิ้ม</p>
            
            <p style="font-size: 16px;">🌻 <b>ทานตะวัน (Sunflower): ตัวแทนของความมั่นคง</b><br>
            ทานตะวันมองแค่พระอาทิตย์ เหมือนที่เค้าก็มองแค่น้องมีน จะคอยเป็นกำลังใจ ความสบายใจ และเป็นความอบอุ่นให้น้องมีนเสมอเลยนะคะ</p>
            
            <div style="text-align: center; margin-top: 30px;">
                <button id="nextBtn" style="padding: 10px 20px; font-size: 18px; background-color: #FF69B4; color: white; border: none; border-radius: 10px; cursor: pointer;">
                    ไปดูความลับหน้าถัดไปกัน! 👉
                </button>
            </div>
        </div>

        <!-- ส่วนที่ 3: ขอเป็นแฟน (ซ่อนไว้จนกว่าจะกดปุ่มไปต่อ) -->
        <div id="proposalContent" style="display: none; margin-top: 30px;">
            <p style="font-size: 18px; line-height: 1.6;">
                ตั้งแต่วันที่ 6 เดือน 6 ที่เราเริ่มคุยกัน จนถึงวันนี้เค้ามีความสุขมาก ๆ เลย น้องมีนเป็นคนที่น่ารักทั้งหน้าตาและนิสัยมาโดยตลอด เค้าตกหลุมรักในสิ่งที่น้องมีนเป็นทั้งความใจดี เข้าใจ และหลาย ๆ อย่างที่เราเข้ากันได้ดีมาก<br><br>
                มาถึงตรงนี้เค้าเคยบอกอะไรน้องมีนไปเยอะมาก ๆ และเค้าหวังว่าน้องมีนจะได้รับความรักและทุก ๆ อย่างที่เค้าตั้งใจทำให้ไปทั้งหมดเลยนะคะ ไม่ว่ายังไงเค้าจะคอยอยู่ข้างน้องมีนเสมอนะคะ แต่คงไม่ใช่แบบเพื่อนแล้วค่ะ
            </p>
            <br>
            <h2 style="color: #FF69B4; font-size: 32px;">เป็นแฟนกันนะคะ</h2>
            
            <div style="position: relative; height: 150px; margin-top: 30px;">
                <button onclick="alert('เย้🎉 ฝากเนื้อฝากตัวด้วยนะคุณแฟน')" 
                        style="padding: 15px 40px; font-size: 22px; background-color: #4CAF50; color: white; border: none; border-radius: 12px; cursor: pointer;">
                    ตกลง
                </button>
                
                <button id="noBtn" 
                        style="padding: 15px 40px; font-size: 22px; background-color: #f44336; color: white; border: none; border-radius: 12px; position: absolute; left: 60%;">
                    ปฏิเสธ
                </button>
            </div>
        </div>
    </div>

    <script>
        const video = document.getElementById("giftVideo");
        const videoContainer = document.getElementById("videoContainer");
        const flowerContent = document.getElementById("flowerContent");
        const proposalContent = document.getElementById("proposalContent");
        const nextBtn = document.getElementById("nextBtn");
        const noBtn = document.getElementById("noBtn");
        const manualNextBtn = document.getElementById("manualNextBtn");

        // ฟังก์ชันสำหรับเปิดหน้าดอกไม้
        function showFlowers() {{
            flowerContent.style.display = "block";
            manualNextBtn.style.display = "none";
        }}

        // เมื่อวิดีโอเล่นจบ ให้โชว์ดอกไม้อัตโนมัติ (ถ้าเบราว์เซอร์รองรับ)
        video.onended = showFlowers;
        
        // หรือถ้าไม่เด้ง ให้กดปุ่มไปต่อเอง
        manualNextBtn.onclick = showFlowers;

        // เมื่อกดปุ่มไปดูความลับ ซ่อนอันเก่า โชว์อันใหม่
        nextBtn.onclick = function() {{
            videoContainer.style.display = "none";
            flowerContent.style.display = "none";
            proposalContent.style.display = "block";
        }};

        // ลูกเล่นปุ่มปฏิเสธหนีเมาส์
        noBtn.addEventListener("mouseover", function() {{
            const x = Math.random() * 250 - 125;
            const y = Math.random() * 150 - 75; 
            noBtn.style.transform = `translate(${{x}}px, ${{y}}px)`;
        }});
    </script>
    """
    
    components.html(html_code, height=900)
