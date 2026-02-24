import cv2
import sys

def main():
    # Inisialisasi kamera (indeks 0 biasanya adalah kamera bawaan)
    cap = cv2.VideoCapture(0)

    # Periksa apakah kamera berhasil dibuka
    if not cap.isOpened():
        print("Error: Tidak dapat mengakses kamera.")
        sys.exit()

    print("Kamera berhasil diakses.")
    print("Tekan 'q' untuk keluar.")

    while True:
        # Tangkap frame demi frame
        ret, frame = cap.read()

        if not ret:
            print("Error: Tidak dapat menerima frame (stream berakhir?).")
            break

        # Tampilkan hasil frame
        cv2.imshow('Camera Feed', frame)

        # Tunggu tombol 'q' untuk ditekan guna keluar dari loop
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Setelah semuanya selesai, lepaskan capture
    cap.release()
    cv2.destroyAllWindows()
    print("Program selesai.")

if __name__ == "__main__":
    main()
