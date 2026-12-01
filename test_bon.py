"""
Script Cepat CLI untuk Menguji Pembacaan Foto Bon Tulis Tangan Langsung dari Terminal
Contoh penggunaan:
    ./venv/bin/python test_bon.py path/to/foto_bon.jpg --api-key AIzaSy...
"""

import sys
import os
import argparse
import json

# Tambahkan src ke path
sys.path.append(os.path.abspath("."))

from src.ocr_bon.extractor import BonExtractor
from src.ocr_bon.preprocessor import BonImagePreprocessor
from PIL import Image


def main():
    parser = argparse.ArgumentParser(description="Test OCR Bon Tulis Tangan via CLI")
    parser.add_argument("image_path", type=str, help="Path ke file gambar bon (JPG/PNG)")
    parser.add_argument("--api-key", type=str, default=None, help="Gemini API Key (atau set env GEMINI_API_KEY)")
    parser.add_argument("--enhance", action="store_true", help="Gunakan pra-pemrosesan citra (kontras & penajaman)")

    args = parser.parse_args()

    if not os.path.exists(args.image_path):
        print(f"❌ Error: File '{args.image_path}' tidak ditemukan!")
        sys.exit(1)

    image_to_process = args.image_path

    if args.enhance:
        print("🔧 Menjalankan Image Preprocessing (Shadow removal & Contrast enhancement)...")
        preprocessor = BonImagePreprocessor()
        orig_img = Image.open(args.image_path)
        enhanced_img = preprocessor.enhance_for_ocr(orig_img)
        enhanced_path = "temp_enhanced_bon.jpg"
        enhanced_img.save(enhanced_path)
        image_to_process = enhanced_path
        print(f"✅ Citra hasil perbaikan disimpan sementara di: {enhanced_path}")

    print(f"🔍 Membaca teks tulisan tangan dari: {args.image_path} ...")
    try:
        extractor = BonExtractor(api_key=args.api_key)
        bon_data = extractor.extract_from_image(image_to_process)

        print("\n" + "=" * 55)
        print("📋 HASIL PEMBACAAN BON TULIS TANGAN:")
        print("=" * 55)
        print(f"• Nomor Bon : {bon_data.nomor_bon or '-'}")
        print(f"• Tanggal   : {bon_data.tanggal or '-'}")
        print(f"• Toko/Dist : {bon_data.nama_supplier_toko or '-'}")
        print("-" * 55)
        print(f"{'Nama Barang':<30} | {'Qty':<6} | {'Satuan':<8}")
        print("-" * 55)
        for item in bon_data.items:
            print(f"{item.nama_barang:<30} | {item.jumlah:<6.0f} | {item.satuan:<8}")
        print("=" * 55)
        if bon_data.catatan:
            print(f"Catatan: {bon_data.catatan}")

        if args.enhance and os.path.exists("temp_enhanced_bon.jpg"):
            os.remove("temp_enhanced_bon.jpg")

    except Exception as e:
        print(f"\n❌ Gagal membaca bon: {e}")


if __name__ == "__main__":
    main()

