
import streamlit as st
import uuid
from datetime import datetime

st.set_page_config(
    page_title="ระบบแจ้งปัญหาท่าอิฐ",
    page_icon="🏘️",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #f5f8f6;
}
h1, h2 {
    color: #145b42;
}
</style>
""", unsafe_allow_html=True)

if "reports" not in st.session_state:
    st.session_state.reports = {}

st.title("🏘️ ระบบแจ้งปัญหาชุมชนท่าอิฐ")
st.write("ศูนย์รับแจ้งปัญหาและร้องเรียนชุมชน")

st.info("แจ้งปัญหาในพื้นที่ เพื่อให้สามารถนำไปตรวจสอบและประสานงานได้")

menu = st.sidebar.selectbox(
    "เลือกเมนู",
    ["แจ้งปัญหา", "ติดตามเรื่องร้องเรียน"]
)

categories = [
    "ขยะและความสะอาด",
    "ถนนชำรุดและหลุมบ่อ",
    "น้ำท่วมและท่อระบายน้ำ",
    "ไฟฟ้าส่องสว่าง",
    "น้ำประปา",
    "การจราจร",
    "เสียงดังและมลพิษ",
    "พื้นที่สาธารณะ",
    "ความปลอดภัย",
    "อื่น ๆ"
]

if menu == "แจ้งปัญหา":

    st.header("📝 แบบฟอร์มแจ้งปัญหา")

    with st.form("report_form"):

        name = st.text_input("ชื่อผู้แจ้ง")
        phone = st.text_input("เบอร์โทรศัพท์")
        location = st.text_input("สถานที่เกิดเหตุ")

        category = st.selectbox(
            "ประเภทปัญหา",
            categories
        )

        detail = st.text_area("รายละเอียดปัญหา")

        photo = st.file_uploader(
            "แนบรูปภาพหลักฐาน",
            type=["jpg", "jpeg", "png"]
        )

        confirm = st.checkbox(
            "ยืนยันว่าข้อมูลที่แจ้งเป็นความจริง"
        )

        submitted = st.form_submit_button(
            "ส่งเรื่องร้องเรียน"
        )

        if submitted:

            if not name or not location or not detail or not confirm:
                st.error("กรุณากรอกข้อมูลที่จำเป็นให้ครบ")

            else:
                ticket = str(uuid.uuid4())[:8].upper()

                st.session_state.reports[ticket] = {
                    "name": name,
                    "phone": phone,
                    "location": location,
                    "category": category,
                    "detail": detail,
                    "date": datetime.now().strftime(
                        "%d/%m/%Y %H:%M"
                    ),
                    "status": "รอตรวจสอบ"
                }

                st.success("รับเรื่องในระบบต้นแบบแล้ว")
                st.subheader("เลขรับเรื่องของคุณ")
                st.code(ticket)
                st.warning(
                    "กรุณาบันทึกเลขรับเรื่องไว้สำหรับติดตาม"
                )

elif menu == "ติดตามเรื่องร้องเรียน":

    st.header("🔎 ติดตามเรื่องร้องเรียน")

    ticket = st.text_input("กรอกเลขรับเรื่อง")

    if st.button("ค้นหาเรื่องร้องเรียน"):

        report = st.session_state.reports.get(
            ticket.strip().upper()
        )

        if report:
            st.success("พบข้อมูลเรื่องร้องเรียน")

            st.write("ประเภท:", report["category"])
            st.write("สถานที่:", report["location"])
            st.write("รายละเอียด:", report["detail"])
            st.write("วันที่แจ้ง:", report["date"])
            st.write("สถานะ:", report["status"])

        else:
            st.error(
                "ไม่พบเรื่องร้องเรียนในรอบการใช้งานนี้"
            )

st.divider()

st.caption(
    "ระบบต้นแบบสำหรับชุมชนท่าอิฐ | ยังไม่ใช่ช่องทางรับเรื่องอย่างเป็นทางการ"
)
