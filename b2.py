from abc import ABC, abstractmethod

class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()]
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")
print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()
    
"""
1. Vòng lặp thể hiện tính Đa hình (Polymorphism) như thế nào?
    Vòng lặp gọi chung phương thức hero.use_ultimate().Python tự động nhận diện đúng loại đối tượng
    (Mage hay Assassin) để thực thi hành vi chiêu cuối tương ứng.
2. Đối tượng Assassin gây văng lỗi NotImplementedError khi nào?
    Lỗi chỉ xảy ra khi vòng lặp chạy đến lượt Assassin và gọi hàm use_ultimate() trong lúc giao tranh.
    Quá trình khởi tạo trước đó đều diễn ra trót lọt.
3. Tại sao báo lỗi muộn như vậy là thảm họa cho trải nghiệm người chơi?
    Sập game (Crash): Đứng máy, văng game giữa pha combat căng thẳng.
    Mất dữ liệu: Trận đấu bị hủy, ảnh hưởng công sức và xếp hạng người chơi.
    Khó kiểm thử: Lỗi khó phát hiện trước khi tung bản cập nhật ra thị trường.
4. Dùng module abc và @abstractmethod sẽ báo lỗi lúc nào?
    Báo lỗi ngay lập tức khi tải ván đấu (lúc khởi tạo Assassin()).
    Chương trình từ chối cho Sát Thủ vào trận, tránh lỗi ngầm.
5. Nguyên lý Fail Fast (Thất bại nhanh / Báo lỗi sớm)Nguyên lý Fail Fast được thể hiện triệt để ở 
    Chủ động dừng chương trình và thông báo lỗi ngay khi khởi động.
    Giúp lập trình viên phát hiện sai sót từ giai đoạn viết code, bảo vệ ổn định cho phần mềm.
"""
