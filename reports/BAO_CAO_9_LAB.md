# Báo cáo giao diện và chức năng 9 lab Flutter

Đã đọc mã nguồn, build và chạy cả 9 lab bằng Flutter Web trên Microsoft Edge, với khung nhìn dọc 430 × 932 px. Ảnh PNG được chụp từ ứng dụng đang chạy ở tỉ lệ điểm ảnh 2, có kích thước 860 × 1864 px. Đây là ảnh bản web ở kích thước điện thoại, không phải ảnh giả lập Android.

Ngày thực hiện: 01/12/2026, múi giờ Asia/Bangkok. Môi trường: Flutter 3.32.5, Dart 3.8.1. Các mô tả dưới đây phản ánh mã nguồn hiện có và trạng thái chạy thực tế.

## Lab 1 I Am Rich

**Thư mục:** `lab1_iamrich`.

**Mục tiêu:** Làm quen cấu trúc ứng dụng Flutter và cách hiển thị tài nguyên ảnh.

**Giao diện:** Thanh tiêu đề màu xanh có dòng chữ “I am rich” ở giữa. Phần nội dung có nền xám và ảnh viên kim cương đỏ trên nền đen, được đặt giữa màn hình.

**Hoạt động:** Đây là màn hình tĩnh, không có nút thao tác hay xử lý dữ liệu đầu vào. Ảnh được tải từ tài nguyên `assets/images/diamond.webp` đã khai báo trong `pubspec.yaml`.

**Kiến thức chính:** `MaterialApp`, `Scaffold`, `AppBar`, `Center`, `Image`, `AssetImage` và khai báo assets.

**Kết quả chạy:** Hiển thị đúng tiêu đề, màu nền và ảnh kim cương.

![Giao diện Lab 1](screenshots/lab01_main.png)

## Lab 2 MiCard

**Thư mục:** `lab2_micard`.

**Mục tiêu:** Xây dựng danh thiếp cá nhân bằng các widget bố cục cơ bản.

**Giao diện:** Trên nền xám, ảnh chân dung cá nhân mặc áo trắng trên nền xanh được cắt thành hình tròn, nằm phía trên tên “LE NGO QUOC BO” và chức danh “Mobile developer”. Hai thẻ bên dưới hiển thị số điện thoại và email kèm biểu tượng tương ứng.

**Hoạt động:** Thông tin liên hệ được khai báo cố định trong mã nguồn. Ảnh đại diện sử dụng ảnh cá nhân từ `D:\Hinh_nen\20230203_205821.jpg`, được sao chép vào tài nguyên `assets/images/avatar.jpg` để ứng dụng tải trực tiếp; chữ sử dụng Google Fonts Lato. Các thẻ hiện chỉ hiển thị thông tin, chưa có thao tác gọi điện hay gửi email.

**Kiến thức chính:** `SafeArea`, `Column`, `CircleAvatar`, `AssetImage`, `Card`, `ListTile`, `Icon` và định dạng chữ.

**Kết quả chạy:** Đã thay ảnh đại diện bằng ảnh `20230203_205821.jpg` và chụp lại giao diện. Ảnh chân dung mới, phông chữ và thông tin liên hệ đều hiển thị đầy đủ.

![Giao diện Lab 2 với ảnh chân dung cá nhân](screenshots/lab02_avatar_moi.png)

## Lab 3 Dice App

**Thư mục:** `lab3_diceapp`.

**Mục tiêu:** Tạo ứng dụng tung xúc xắc, thực hành trạng thái và số ngẫu nhiên.

**Giao diện:** Hai xúc xắc màu trắng với chấm đen được đặt cạnh nhau ở giữa màn hình nền vàng. Mỗi xúc xắc nằm trong một nút có thể nhấn.

**Hoạt động:** Ban đầu cả hai xúc xắc đều có giá trị 5. Khi nhấn một trong hai, chương trình sinh lại giá trị cho cả hai bằng `Random().nextInt(6) + 1`, sau đó gọi `setState()` để đổi ảnh tương ứng.

**Kiến thức chính:** `StatefulWidget`, `setState`, `Random`, `Row`, `Expanded`, `TextButton` và ảnh theo tên tệp.

**Kết quả chạy:** Sau thao tác nhấn, cặp xúc xắc chuyển từ 5–5 thành 3–2 trong lần chụp này. Các lần tung khác có thể cho kết quả khác.

![Giao diện ban đầu Lab 3](screenshots/lab03_main.png)

![Lab 3 sau khi tung xúc xắc](screenshots/lab03_after_tap.png)

## Lab 4 Magic 8 Ball

**Thư mục:** `lab4_magic8ballapp`.

**Mục tiêu:** Xây dựng ứng dụng trả lời ngẫu nhiên khi người dùng chạm vào quả cầu.

**Giao diện:** Màn hình nền xám đậm với tiêu đề “Magic 8 Ball Game”. Ở giữa là ảnh quả cầu đen có ô câu trả lời màu xanh.

**Hoạt động:** Ban đầu ứng dụng hiển thị `ball1.png`. Mỗi lần nhấn quả cầu, `ballNumber` được chọn ngẫu nhiên từ 1 đến 5 rồi giao diện đổi sang ảnh `images/ballN.png`. Ứng dụng không có ô nhập câu hỏi; câu trả lời nằm sẵn trong các ảnh.

**Kiến thức chính:** Sự kiện `onPressed`, trạng thái, sinh số ngẫu nhiên và cập nhật tài nguyên ảnh.

**Kết quả chạy:** Ảnh ban đầu hiển thị “YES”; lần nhấn được chụp lại cũng cho câu trả lời “YES”. Chương trình có thể chọn lại cùng ảnh do cơ chế ngẫu nhiên.

![Giao diện ban đầu Lab 4](screenshots/lab04_main.png)

![Lab 4 sau khi nhấn quả cầu](screenshots/lab04_after_tap.png)

## Lab 5 Xylophone

**Thư mục:** `lab5_xylophone`.

**Mục tiêu:** Xây dựng đàn xylophone đơn giản với các phím màu và tài nguyên âm thanh.

**Giao diện:** Bảy phím chữ nhật trải ngang toàn màn hình, xếp từ trên xuống dưới theo màu đỏ, cam, vàng, xanh lá, xanh dương, chàm và tím. Các phím chia đều chiều cao màn hình.

**Hoạt động:** Mỗi phím gọi `playSound()` với một số từ 1 đến 7. Hàm này tạo `AudioPlayer` rồi phát tài nguyên `note1.wav` đến `note7.wav` qua gói `audioplayers`.

**Kiến thức chính:** Tách hàm dựng widget dùng lại, tham số có tên, `Expanded`, `TextButton` và phát âm thanh từ assets.

**Kết quả chạy:** Bảy phím hiển thị đầy đủ và đã được nhấn lần lượt. Lần kiểm tra tự động này không đánh giá chất lượng âm thanh bằng nghe trực tiếp.

![Giao diện Lab 5](screenshots/lab05_main.png)

## Lab 6 Quizzler

**Thư mục:** `lab6_quizzler`.

**Mục tiêu:** Xây dựng trò chơi câu hỏi đúng sai có lưu kết quả từng lượt.

**Giao diện:** Câu hỏi chữ trắng nằm trên nền tối. Phía dưới là nút “True” màu xanh lá và “False” màu đỏ. Hàng biểu tượng ở cuối màn hình ghi nhận câu trả lời đúng bằng dấu tích xanh và sai bằng dấu chéo đỏ.

**Hoạt động:** Danh sách gồm bốn câu hỏi. Khi người dùng trả lời, ứng dụng đối chiếu đáp án, thêm biểu tượng kết quả và chuyển câu tiếp theo. Sau câu cuối, hộp thoại “Completed Game!” xuất hiện; nút “Start over” đóng hộp thoại và đặt lại trò chơi.

**Kiến thức chính:** Lớp dữ liệu `Question`, danh sách, biến chỉ số, xử lý điều kiện, `setState`, `showDialog` và `AlertDialog`.

**Kết quả chạy:** Chọn “False” ở câu đầu đã chuyển sang câu hỏi về nhiệt độ sôi của nước và xuất hiện dấu tích xanh. Sau bốn lượt, hộp thoại hoàn thành hiển thị đúng.

![Giao diện ban đầu Lab 6](screenshots/lab06_main.png)

![Lab 6 sau khi trả lời](screenshots/lab06_answer.png)

![Hộp thoại hoàn thành Lab 6](screenshots/lab06_completed.png)

## Lab 7 Destini

**Thư mục:** `lab7_destini`.

**Mục tiêu:** Xây dựng trò chơi kể chuyện tương tác với nhiều nhánh lựa chọn.

**Giao diện:** Ảnh phong cảnh phủ toàn màn hình, phần truyện viết bằng chữ trắng ở giữa. Hai nút màu đỏ và xanh ở phía dưới hiển thị các lựa chọn bằng tiếng Việt.

**Hoạt động:** `StoryBrain` lưu danh sách sáu đoạn truyện và xác định đoạn tiếp theo dựa trên lựa chọn. Lần chạy minh họa đi theo nhánh “Chạy trốn” → “Vào nhà” → kết thúc bị nhốt.

**Kiến thức chính:** Tách dữ liệu và xử lý nghiệp vụ khỏi giao diện, lớp `Story`, `switch`, chỉ số trạng thái, `Visibility` và ảnh nền bằng `BoxDecoration`.

**Kết quả chạy:** Câu chuyện chuyển nhánh đúng theo nút được nhấn. Ở màn kết thúc, cả hai nút bị ẩn bởi `buttonShouldBeVisible()`. Vì vậy dù dữ liệu có chữ “Chơi lại”, người dùng chưa thể nhấn để bắt đầu lại từ màn này. Ngoài ra, hai lựa chọn tại đoạn gặp hướng dẫn viên hiện đều dẫn tới cùng đoạn kết.

![Giao diện ban đầu Lab 7](screenshots/lab07_main.png)

![Nhánh truyện Lab 7](screenshots/lab07_branch.png)

![Màn kết thúc Lab 7](screenshots/lab07_ending.png)

## Lab 8 BMI Calculator

**Thư mục:** `lab8_bmi_caculator`.

**Mục tiêu:** Tạo giao diện nhập thông số cơ thể và tính chỉ số BMI.

**Giao diện:** Thanh tiêu đề “BMI Calculator”; bên dưới là hai ô chọn nam/nữ, thanh trượt chiều cao, hai bộ tăng giảm tuổi và cân nặng, cùng nút vuốt “CALCULATE”. Màn kết quả có đồng hồ BMI, số điểm, phân loại và các nút “Re-calculate”, “Share”.

**Hoạt động:** BMI được tính bằng cân nặng chia cho bình phương chiều cao tính theo mét. Thông số mặc định là 150 cm, 50 kg và 30 tuổi, cho kết quả làm tròn 22.2. Tuổi được truyền sang màn kết quả để chia sẻ; giới tính hiện được lưu nhưng chưa tham gia công thức.

**Kiến thức chính:** Chia nhỏ widget, callback truyền dữ liệu lên widget cha, `Slider`, điều hướng, tính toán số học, đồng hồ hiển thị và tích hợp chia sẻ.

**Kết quả chạy:** Màn nhập hiển thị đầy đủ. Vuốt “CALCULATE” mở màn “BMI Score” với điểm 22.2 và trạng thái “Normal”. Chức năng chia sẻ ra ứng dụng khác chưa được thực hiện trong lần chụp.

![Giao diện nhập Lab 8](screenshots/lab08_main.png)

![Màn kết quả BMI Lab 8](screenshots/lab08_result.png)

## Lab 9 Clima

**Thư mục:** `lab9_clima`.

**Mục tiêu:** Lấy dữ liệu thời tiết qua HTTP, chuyển JSON thành đối tượng Dart và hiển thị lên giao diện.

**Giao diện:** Nền tím xanh, phía trên có tên địa điểm, nhiệt độ và tình trạng thời tiết. Bên dưới là ngày giờ, ảnh mặt trời và mây, cùng thẻ tím đậm gồm sáu thông số: gió, nhiệt độ cao nhất, nhiệt độ thấp nhất, độ ẩm, áp suất và áp suất mực nước biển.

**Hoạt động:** Khi khởi tạo màn hình, ứng dụng gọi OpenWeatherMap bằng tọa độ cố định trong mã nguồn. Trong lúc chờ dữ liệu, màn hình hiển thị vòng xoay. Sau khi nhận dữ liệu, các lớp `WeatherData`, `Temperature`, `Wind` và `WeatherInfo` phân tích JSON; nhiệt độ được đổi từ Kelvin sang Celsius.

**Kiến thức chính:** `http`, `async`, `Future`, `jsonDecode`, factory constructor, `initState`, `setState`, định dạng ngày giờ bằng `intl` và giao diện tải bất đồng bộ.

**Kết quả chạy:** API trả HTTP 200. Ảnh chụp hiển thị địa điểm “Ap Ba”, nhiệt độ 28.98°C, trạng thái “Clouds”, độ ẩm 74% và áp suất 1016 hPa. Đây là dữ liệu nhận được trong lần chạy, có thể thay đổi khi chạy lại.

**Điểm cần lưu ý:** Mã nguồn hiện gắn nhãn gió là `km/h` nhưng chưa chuyển đổi giá trị API, đồng thời gắn nhãn `Sea-Level` là `m` dù dữ liệu này biểu thị áp suất. Ảnh thời tiết luôn là `cloudy.png`; chưa thay đổi theo điều kiện. Luồng lỗi API chưa hiển thị thông báo thân thiện.

![Giao diện Lab 9 với dữ liệu API thực tế](screenshots/lab09_main.png)

## Chạy lại và xem ảnh

Trong thư mục từng lab, dùng các lệnh sau để chạy trực tiếp:

```powershell
flutter pub get
flutter run -d edge
```

Để tạo lại bản web đã dùng cho lần chụp này:

```powershell
flutter build web --release --no-pub
```

Sau khi cả chín bản web đã được build, có thể dùng công cụ chụp đi kèm, yêu cầu Python, gói Playwright và Microsoft Edge:

```powershell
python reports/capture_labs.py
```

Lệnh này chạy các máy chủ cục bộ, mở trình duyệt headless, chụp ảnh, ghi kết quả runtime và đóng các tài nguyên khi hoàn tất. Có thể thêm số lab để chỉ chụp một số bài, ví dụ `python reports/capture_labs.py 7 8 9`.

Ảnh riêng nằm trong `screenshots/`; nhật ký build và runtime nằm trong `logs/`. Việc kiểm tra ở đây bao gồm build, hiển thị và các thao tác được nêu cho từng bài; không thay thế kiểm thử trên thiết bị Android/iOS.
