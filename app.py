import streamlit as st

# Tajuk aplikasi
st.title("Kalkulator BMI Klinik")
st.write("Sistem pengiraan Indeks Jisim Badan (BMI) pesakit.")

# Input pengguna
berat = st.number_input(
    "Berat (kg)",
    min_value=0.0,
    step=0.1
)

tinggi = st.number_input(
    "Tinggi (meter)",
    min_value=0.0,
    step=0.01
)

# Butang kira BMI
if st.button("Kira BMI"):

    try:
        # Pengiraan BMI
        bmi = berat / (tinggi * tinggi)

    except ValueError:
        st.error("Ralat: Sila masukkan nilai nombor yang sah.")

    except ZeroDivisionError:
        st.error("Ralat: Tinggi tidak boleh bernilai 0.0 meter.")

    except Exception:
        st.error("Ralat tidak dijangka telah berlaku.")

    else:
        # Jika pengiraan berjaya
        st.success(f"Pengiraan berjaya! BMI anda ialah: {bmi:.2f}")

        # Kategori BMI
        if bmi < 18.5:
            st.info("Kategori: Kurang berat badan")
        elif bmi < 25:
            st.info("Kategori: Berat badan normal")
        elif bmi < 30:
            st.info("Kategori: Lebih berat badan")
        else:
            st.info("Kategori: Obesiti")

    finally:
        # Akan dijalankan sama ada berjaya atau gagal
        st.info("Sistem selesai memproses permintaan anda.")


# Bahagian rekod pesakit lama
st.subheader("Rekod Pesakit Lama")

if st.button("Papar Rekod Lama"):

    try:
        # Buka fail rekod pesakit
        with open("rekod_pesakit.txt", "r") as file:
            rekod = file.read()

        st.text_area(
            "Rekod Pesakit",
            rekod,
            height=200
        )

    except FileNotFoundError:
        st.warning("Fail rekod belum diwujudkan.")

    except Exception as e:
        st.error(f"Ralat berlaku ketika membaca fail: {e}")