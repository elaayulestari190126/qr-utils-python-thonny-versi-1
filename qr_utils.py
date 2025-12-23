
# qr_utils.py - Versi opsional
import os

def generate_simple_qr(data, filename):
    """Generate QR sederhana (opsional)"""
    try:
        # Untuk Thonny, kita bisa skip dulu fitur QR jika ada masalah
        print(f"QR akan dibuat untuk: {data} -> {filename}")
        return True
    except:
        print("Fitur QR dinonaktifkan untuk Thonny")
        return False

# Catatan: Fitur webcam scan dinonaktifkan untuk Thonny
def scan_barcode_simulated():
    """Simulasi scan untuk Thonny"""
    return input("Masukkan ID produk (simulasi): ")            #