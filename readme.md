# Chapter 4 – Raspberry Pi with Python: mã nguồn tách từ slide

Gói này tập hợp các đoạn mã trong `ch04.pptx` thành từng tệp `.py` để có thể sao chép/chạy trực tiếp. Mỗi tệp có ghi số slide nguồn ở phần đầu.

## Cấu trúc

- `01_unit1_cpu_led/` – GPIO Zero, LED, `psutil`, đọc/ghi tệp và dự án giám sát CPU.
- `02_unit2_sensor_span/` – MCP3008 + biến trở, HC-SR04 và dự án giới hạn khoảng cách.
- `03_unit3_visualization/` – biểu đồ `matplotlib` và trực quan nhiệt độ DHT11.
- `04_unit4_voice_led/` – thu âm WAV, Speech-to-Text bằng OpenAI và điều khiển LED bằng giọng nói.

## Cài đặt nhanh trên Raspberry Pi OS

Tại thư mục này, chạy:

```bash
chmod +x install_pi_os.sh
./install_pi_os.sh
source .venv/bin/activate
```

Sau đó chạy ví dụ, chẳng hạn:

```bash
python3 01_unit1_cpu_led/led3.py
python3 02_unit2_sensor_span/pot.py
python3 03_unit3_visualization/plt_1.py
python3 04_unit4_voice_led/record_wav.py
```

Đối với các tệp dùng GPIO, ưu tiên chạy trên Raspberry Pi thật. Nhấn `Ctrl+C` để dừng các chương trình chạy liên tục.

## Unit 4 – OpenAI API

Các tệp `wave_to_text.py`, `voice_led_control.py`, `voice_led_control2.py` và `voice_led_control_3led_exercise_solution.py` yêu cầu biến môi trường `OPENAI_API_KEY`:

```bash
export OPENAI_API_KEY="sk-..."
```

Quy trình có tệp WAV:

```bash
cd 04_unit4_voice_led
python3 record_wav.py
python3 wave_to_text.py
python3 voice_led_control.py
```

Quy trình ghi âm trực tiếp vào bộ nhớ:

```bash
cd 04_unit4_voice_led
python3 voice_led_control2.py
```

## Lưu ý phần cứng quan trọng

1. Tất cả số chân GPIO trong mã GPIO Zero là **BCM GPIO**, không phải số chân vật lý.
2. LED phải mắc qua điện trở hạn dòng (thường 220–330 Ω), cực âm đi về GND.
3. Với HC-SR04, chân `ECHO` ra mức 5 V. Không được nối thẳng vào GPIO Raspberry Pi 3.3 V; cần mạch chia áp hoặc level shifter trước chân ECHO.
4. MCP3008 sử dụng SPI0/CE0 theo slide: SCLK GPIO11, MISO GPIO9, MOSI GPIO10, CE0 GPIO8; biến trở vào CH7.
5. `temp_visualization.py` dùng driver DHT hiện tại `adafruit_dht`; `temp_visualization_legacy_Adafruit_DHT.py` giữ lại cách viết của slide để tham khảo, nhưng thư viện cũ có thể không cài được trên Raspberry Pi OS/Python mới.

## Các chỉnh sửa nhỏ để mã chạy ổn định hơn

Bản slide có một vài điểm gây lỗi hoặc hành vi không như mô tả. Các tệp trong gói đã được chuẩn hóa tối thiểu:

- Các vòng lặp vô hạn có xử lý `Ctrl+C`, tắt LED và đóng log bằng `finally`.
- `cpu_usage.py` và `ultrasonic_span.py` đóng log đúng cách thay vì gọi `file.close()` ở vị trí không thể đạt tới sau `while True`.
- `ultrasonic.py` có `sleep(0.5)` để không in liên tục và không chiếm 100% CPU.
- `temp_visualization.py` đọc DHT11 mỗi 2 giây (DHT11 không phù hợp với chu kỳ 20 ms trên slide) và dùng `float` thay cho `np.float` đã lỗi thời.
- `voice_led_control.py` và `voice_led_control2.py` bổ sung lệnh `turn off`, đồng thời tắt LED sau 5 giây cho lệnh `turn on` như mô tả của slide.
- Các log được ghi cạnh tệp mã để chạy được ở bất kỳ thư mục nào, thay vì cố định tại `/home/pi/Toy_projects/`.

Chi tiết ánh xạ slide–tệp nằm trong `SLIDE_TO_FILE.md`; nội dung chuẩn hóa nằm trong `CHANGES_FROM_SLIDES.md`.
