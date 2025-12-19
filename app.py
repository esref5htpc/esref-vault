import streamlit as st

# Sayfa Ayarları ve Tema rengi (Mavi-Gri tonları)
st.set_page_config(page_title="Esref-Vault", page_icon="🔐", layout="centered")

# Hafif Süslü Başlık Kısmı
st.markdown("<h1 style='text-align: center; color: #1E3A8A;'>🔐 Esref-Vault</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6B7280;'>Secure Cryptography Interface</p>", unsafe_allow_html=True)
st.markdown("---")

# Özel Alfabe
alfabe = "abcçdefgğhıijklmnoöprsştuüvyz .,;*+=-_!'^#?!ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ1234567890"

# İşlem Seçimi (Tabs kullanarak daha modern bir geçiş yapalım)
tab1, tab2 = st.tabs(["🔒 Encryption", "🔓 Decryption"])

with tab1:
    st.subheader("Encrypt Document")
    file_enc = st.file_uploader("Select file to secure", type=['txt', 'py', 'html', 'json'], key="enc")
    key_enc = st.text_input("Secret Key", type="password", key="k1")

    if st.button("Generate Encrypted File"):
        if file_enc and key_enc:
            with st.spinner('Encrypting...'):
                content = file_enc.read().decode("utf-8")
                encrypted = ""
                for k in range(len(content)):
                    k_key = k % len(key_enc)
                    if content[k] in alfabe:
                        new_index = (alfabe.find(content[k]) + alfabe.find(key_enc[k_key])) % len(alfabe)
                        encrypted += alfabe[new_index]
                    else:
                        encrypted += content[k]
                
                st.success("Success!")
                st.download_button("📥 Download Encrypted Result", encrypted, file_name="vault_locked.txt")
        else:
            st.warning("Action required: Please upload a file and enter a key.")

with tab2:
    st.subheader("Decrypt Document")
    file_dec = st.file_uploader("Select encrypted file", key="dec")
    key_dec = st.text_input("Secret Key", type="password", key="k2")

    if st.button("Recover Original File"):
        if file_dec and key_dec:
            content = file_dec.read().decode("utf-8")
            decrypted = ""
            alf_len = len(alfabe)
            for k in range(len(content)):
                k_key = k % len(key_dec)
                if content[k] in alfabe:
                    diff = alfabe.find(content[k]) - alfabe.find(key_dec[k_key])
                    decrypted += alfabe[diff % alf_len]
                else:
                    decrypted += content[k]
            
            st.info("Decryption Complete")
            with st.expander("Show Preview"):
                st.text_area("", decrypted, height=200)
            st.download_button("📥 Download Decrypted Result", decrypted, file_name="vault_unlocked.txt")

# Footer (Daha şık bir imza)
st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    st.caption("Engine: Vigenère-Esref v2.0")
with col2:
    st.markdown("<p style='text-align: right; font-size: 0.8rem; color: gray;'>Developed by Esref</p>", unsafe_allow_html=True)
