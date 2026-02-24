@echo off
echo Membuka kamera...
python camera.py
if %errorlevel% neq 0 (
    echo Terjadi kesalahan saat menjalankan program.
    pause
)
pause
