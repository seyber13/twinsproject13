import streamlit as st
from streamlit_option_menu import option_menu
from fpdf import FPDF
import base64
from datetime import datetime

# --- 1. KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="MomentWisuda - Jasa Foto Terbaik",
    page_icon="🎓",
    layout="centered"
)

# --- 2. DATA PAKET FOTO (DATABASE SEDERHANA) ---
PAKET_FOTO = {
    "Paket Hemat (Bronze)": {
        "harga": 350000,
        "detail": "1 Jam Sesi, 20 File Edit, Unlimited File Mentah, Google Drive Link."
    },
    "Paket Keren (Silver)": {
        "harga": 650000,
        "detail": "2 Jam Sesi, 40 File Edit, 1 Cetak 10R + Frame, Flashdisk 8GB."
    },
    "Paket Sultan (Gold)": {
        "harga": 1200000,
        "detail": "Unlimited Time, Semua File Edit Tone, Album Kolase, Video Cinematic 1 Menit."
    }
}

# --- 3. FUNGSI UTILITY (PDF & WHATSAPP) ---

def generate_invoice(nama, kampus, tgl, paket, harga, hp):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Header
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="MOMENT WISUDA - BOOKING CONFIRMATION", ln=True, align='C')
    pdf.ln(10)
    
    # Isi Data
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, txt=f"Tanggal Cetak: {datetime.now().strftime('%Y-%m-%d %H:%M')}", ln=True)
    pdf.ln(5)
    
    pdf.cell(0, 10, txt=f"Nama Klien   : {nama}", ln=True)
    pdf.cell(0, 10, txt=f"Universitas  : {kampus}", ln=True)
    pdf.cell(0, 10, txt=f"No. WhatsApp : {hp}", ln=True)
    pdf.cell(0, 10, txt=f"Tanggal Foto : {tgl}", ln=True)
    pdf.ln(5)
    
    # Detail Paket
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, txt="Rincian Pesanan:", ln=True)
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, txt=f"Paket Dipilih: {paket}", ln=True)
    pdf.cell(0, 10, txt=f"Total Tagihan: Rp {harga:,}".replace(',', '.'), ln=True)
    
    pdf.ln(20)
    pdf.set_font("Arial", 'I', 10)
    pdf.multi_cell(0, 10, txt="Harap tunjukkan file ini kepada fotografer saat hari H.\nSilakan lakukan DP sebesar 50% ke BCA 1234567890 a.n MomentWisuda.")
    
    filename = f"Invoice_{nama.replace(' ', '_')}.pdf"
    pdf.output(filename)
    return filename

def get_download_link(file_path):
    with open(file_path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode()
    return f'<a href="data:application/octet-stream;base64,{b64}" download="{file_path}" style="background-color:#4CAF50; color:white; padding:10px; text-decoration:none; border-radius:5px;">📥 Download Bukti Booking (PDF)</a>'

def create_whatsapp_link(nama, paket, tgl):
    # Format pesan WA otomatis
    pesan = f"Halo Admin, saya {nama} ingin konfirmasi booking {paket} untuk tanggal {tgl}. Mohon infonya."
    pesan_encoded = pesan.replace(" ", "%20")
    return f"https://wa.me/6281234567890?text={pesan_encoded}"

# --- 4. HALAMAN-HALAMAN ---

def home():
    st.image("https://images.unsplash.com/photo-1523050854058-8df90110c9f1?q=80&w=1000&auto=format&fit=crop", use_container_width=True)
    st.title("🎓 Abadikan Momen Wisudamu!")
    st.write("""
    Selamat datang di **MomentWisuda**. Kami menyediakan jasa fotografi profesional untuk hari spesial Anda.
    
    **Kenapa Memilih Kami?**
    * 📸 Fotografer Berpengalaman
    * ✨ Editing Tone Kekinian
    * 🚀 File Cepat Jadi (H+3 Hari)
    """)
    
    st.info("👈 Silakan cek menu **Daftar Harga** atau langsung **Booking** di sidebar!")

def price_list():
    st.header("📋 Daftar Paket Foto")
    
    col1, col2, col3 = st.columns(3)
    
    paket_names = list(PAKET_FOTO.keys())
    
    with col1:
        st.markdown("### 🥉 Bronze")
        st.write(PAKET_FOTO[paket_names[0]]['detail'])
        st.metric("Harga", f"Rp {PAKET_FOTO[paket_names[0]]['harga']:,}")

    with col2:
        st.markdown("### 🥈 Silver (Best Seller)")
        st.write(PAKET_FOTO[paket_names[1]]['detail'])
        st.metric("Harga", f"Rp {PAKET_FOTO[paket_names[1]]['harga']:,}")

    with col3:
        st.markdown("### 🥇 Gold")
        st.write(PAKET_FOTO[paket_names[2]]['detail'])
        st.metric("Harga", f"Rp {PAKET_FOTO[paket_names[2]]['harga']:,}")

def booking_form():
    st.header("📅 Formulir Pemesanan")
    st.write("Isi data diri Anda untuk mengamankan slot foto.")
    
    with st.form("form_booking"):
        col1, col2 = st.columns(2)
        
        with col1:
            nama = st.text_input("Nama Lengkap")
            kampus = st.text_input("Nama Universitas / Kampus")
            no_hp = st.text_input("Nomor WhatsApp (Contoh: 628xxx)")
        
        with col2:
            tanggal = st.date_input("Tanggal Wisuda")
            jam = st.time_input("Jam Mulai Foto")
            paket_pilihan = st.selectbox("Pilih Paket", list(PAKET_FOTO.keys()))
        
        lokasi = st.text_area("Lokasi Foto (Contoh: Halaman Rektorat UI)")
        
        submit = st.form_submit_button("✅ Pesan Sekarang")
    
    if submit:
        if not nama or not no_hp:
            st.error("⚠️ Harap isi Nama dan Nomor WhatsApp!")
        else:
            # Hitung Harga
            harga_final = PAKET_FOTO[paket_pilihan]['harga']
            
            # Tampilkan Konfirmasi di Layar
            st.success("🎉 Pesanan Berhasil Dibuat!")
            st.markdown("---")
            st.subheader("Rincian Tagihan")
            st.write(f"**Nama:** {nama}")
            st.write(f"**Paket:** {paket_pilihan}")
            st.write(f"**Total Harga:** Rp {harga_final:,}".replace(',', '.'))
            
            # Buat PDF
            file_pdf = generate_invoice(nama, kampus, str(tanggal), paket_pilihan, harga_final, no_hp)
            
            col_a, col_b = st.columns(2)
            with col_a:
                st.markdown(get_download_link(file_pdf), unsafe_allow_html=True)
            with col_b:
                wa_link = create_whatsapp_link(nama, paket_pilihan, tanggal)
                st.markdown(f'<a href="{wa_link}" target="_blank" style="background-color:#25D366; color:white; padding:10px; text-decoration:none; border-radius:5px;">💬 Konfirmasi ke WhatsApp Admin</a>', unsafe_allow_html=True)

def about():
    st.header("ℹ️ Tentang Kami")
    st.write("MomentWisuda berbasis di Jakarta, melayani area Jabodetabek.")
    st.write("Hubungi kami di:")
    st.write("📞 WhatsApp: 0812-3456-7890")
    st.write("📸 Instagram: @momentwisuda_contoh")

# --- 5. MAIN NAVIGATION ---

def main():
    with st.sidebar:
        st.title("Menu Navigasi")
        selected = option_menu(
            menu_title=None,
            options=["Home", "Daftar Harga", "Booking Foto", "Tentang"],
            icons=["house", "list-task", "camera-fill", "info-circle"],
            default_index=0,
            styles={
                "nav-link-selected": {"background-color": "#FFC107", "color": "black"},
            }
        )
    
    if selected == "Home":
        home()
    elif selected == "Daftar Harga":
        price_list()
    elif selected == "Booking Foto":
        booking_form()
    elif selected == "Tentang":
        about()

if __name__ == '__main__':
    main()