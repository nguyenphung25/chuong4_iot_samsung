# Các điểm đã chuẩn hóa so với mã hiển thị trên slide

Mục tiêu là giữ nguyên logic giảng dạy, nhưng các tệp được tạo có thể chạy thực tế hơn.

| Tệp | Chuẩn hóa |
|---|---|
| `led1.py`, `led2.py`, `led4.py` | Thêm tắt/đóng LED khi nhấn `Ctrl+C`. |
| `led3.py` | Thêm prompt và lệnh `exit`/`quit`; phần điều khiển `on`/`off` giữ nguyên. |
| `cpu_usage.py` | Đưa việc đóng log vào `finally`; log ở cùng thư mục mã; dùng định dạng thời gian chuẩn `%Y/%m/%d %H:%M:%S`. |
| `pot_spidev_legacy.py` | Thêm `spi.close()` khi dừng. |
| `ultrasonic_rpi_gpio_legacy.py` | Giữ cấu hình GPIO17/GPIO18 đúng như slide 49 và thêm dọn GPIO trong `finally`. Dùng bản GPIO Zero trong `ultrasonic.py` khi làm trên Pi 5. |
| `ultrasonic.py` | Thêm chu kỳ đo 0.5 s. |
| `ultrasonic_span.py` | Đóng log đúng cách; log ở cùng thư mục mã. |
| `temp_visualization.py` | Dùng thư viện CircuitPython DHT hiện hành, chu kỳ 2 giây và xử lý lúc sensor trả về `None`. |
| `temp_visualization_legacy_Adafruit_DHT.py` | Lưu bản gần với slide, thay `np.float` bằng `float` để tránh lỗi NumPy mới. |
| `wave_to_text.py` và các tệp voice | Lấy text theo dạng trả về hiện hành của OpenAI SDK (`transcription.text`), vẫn giữ model `gpt-4o-transcribe` và `response_format="text"`. |
| `voice_led_control.py`, `voice_led_control2.py` | Thêm nhánh `turn off`; lệnh `turn on` bật 5 giây rồi tắt đúng mô tả trên slide. |
| `voice_led_control_3led_exercise_solution.py` | Là lời giải hoàn chỉnh cho yêu cầu slide 114, không phải đoạn mã đầy đủ xuất hiện sẵn trong slide. |
