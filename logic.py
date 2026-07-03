from datetime import datetime

def sahkan_input(nama, nokp):
    if nama.strip() == "":
        return False, "Nama tidak boleh kosong."

    if len(nokp) != 12 or not nokp.isdigit():
        return False, "Nombor kad pengenalan mesti mengandungi 12 digit."

    if not nokp.isdigit():
        return False, "No.KP hanya boleh mengadungi nombor."
    tarikh = nokp[:6]

    try:
        datetime.strptime(tarikh, "%y%m%d")
    except ValueError:
        return False, "Tarikh lahir dalam nombor kad pengenalan tidak sah."

    return True, ""

def dapatkan_nama_berformat(nama, nokp):
    digit_akhir = nokp[-1:]
    if digit_akhir in ['1', '3', '5', '7', '9']:
        gelaran = "Encik"
    else:
        gelaran = "Cik"
    return f"{gelaran} {nama}"

def kira_umur(nokp):
    tahun_lahir = int(nokp[:2])
    bulan_lahir = int(nokp[2:4])
    hari_lahir = int(nokp[4:6])
    tahun_sekarang = datetime.today().year % 100

    if tahun_lahir <= tahun_sekarang:
        tahun_lahir += 2000
    else:
        tahun_lahir += 1900

    tarikh_lahir = datetime(tahun_lahir, bulan_lahir, hari_lahir)
    hari_ini = datetime.today()

    jumlah_bulan = (hari_ini.year - tarikh_lahir.year) * 12 + (hari_ini.month - tarikh_lahir.month)
    if hari_ini.day < tarikh_lahir.day:
        jumlah_bulan -= 1

        umur_tahun = jumlah_bulan // 12
        umur_bulan = jumlah_bulan % 12

    return f"Umur: {umur_tahun} tahun, {umur_bulan} bulan"
