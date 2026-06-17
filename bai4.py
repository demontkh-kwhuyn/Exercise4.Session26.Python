'''
Hàm __add__(self, other):
    Nếu other là một instance của Equipment:
        Tên mới = "Fusion(" + self.name + " + " + other.name + ")"
        Base damage mới = self.base_damage + other.base_damage (nếu other là MagicSword thì lấy base_damage của nó)
        Cấp cường hóa mới = self.upgrade_level + other.upgrade_level
        Trả về một đối tượng Weapon mới(Tên mới, Base damage mới, Cấp cường hóa mới)
    Ngược lại:
        Trả về thông báo lỗi "Chỉ có thể dung hợp giữa các trang bị!"
'''
from abc import ABC, abstractmethod

class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self) -> int:
        pass


class Weapon(Equipment):
    def __init__(self, name: str, base_damage: int, upgrade_level: int = 0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self) -> int:
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể so sánh giữa các trang bị!")
            return NotImplemented
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            print("Chỉ có thể dung hợp giữa các trang bị!")
            return NotImplemented
            
        new_name = f"Fusion({self.name} + {other.name})"
        new_upgrade = self.upgrade_level + other.upgrade_level
        
        # Lấy sát thương gốc (nếu là MagicSword thì lấy thuộc tính base_damage gốc của nó)
        new_base = self.base_damage + other.base_damage
        
        # Trả về một đối tượng Weapon mới theo yêu cầu đề bài
        return Weapon(new_name, new_base, new_upgrade)


class MagicMixin:
    def __init__(self, magic_power: int):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"Vũ khí phát sáng với quyền năng phép thuật chí cao!")


class MagicSword(Weapon, MagicMixin):
    def __init__(self, name: str, base_damage: int, upgrade_level: int, magic_power: int):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self) -> int:
        return self.base_damage + (self.upgrade_level * 10) + self.magic_power


def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
                if not inventory:
                    print("Kho vũ khí hiện đang trống.")
                    print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
                else:
                    print(f"{'STT':<5} | {'Tên vũ khí':<20} | {'Loại':<12} | {'Cấp':<5} | {'Sát thương tổng'}")
                    print("-" * 65)
                    for idx, item in enumerate(inventory, 1):
                        loai = "MagicSword" if isinstance(item, MagicSword) else "Weapon"
                        print(f"{idx:<5} | {item.name:<20} | {loai:<12} | {item.upgrade_level:<5} | {item.calculate_total_damage()}")
            
            case "2":
                print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
                name = input("Nhập tên vũ khí: ").strip()
                try:
                    base_damage = int(input("Nhập sát thương gốc: "))
                    if base_damage <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    upgrade_level = int(input("Nhập cấp cường hóa: "))
                    if upgrade_level <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                    
                    # Chuẩn hóa chữ cái đầu giống format đề bài
                    name = name.title()
                    wp = Weapon(name, base_damage, upgrade_level)
                    inventory.append(wp)
                    
                    print("\n>> Rèn vũ khí vật lý thành công!")
                    print(f"Tên vũ khí: {wp.name}")
                    print("Loại: Weapon")
                    print(f"Cấp cường hóa: {wp.upgrade_level}")
                    print(f"Sát thương tổng: {wp.calculate_total_damage()}")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")

            case "3":
                print("\n--- RÈN KIẾM MA THUẬT ---")
                name = input("Nhập tên kiếm ma thuật: ").strip()
                try:
                    base_damage = int(input("Nhập sát thương gốc: "))
                    if base_damage <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    upgrade_level = int(input("Nhập cấp cường hóa: "))
                    if upgrade_level <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    magic_power = int(input("Nhập sức mạnh phép thuật: "))
                    if magic_power <= 0:
                        print("Giá trị phải lớn hơn 0!")
                        continue
                        
                    name = name.title()
                    ms = MagicSword(name, base_damage, upgrade_level, magic_power)
                    inventory.append(ms)
                    
                    print("\n>> Rèn kiếm ma thuật thành công!")
                    print(f"Tên vũ khí: {ms.name}")
                    print("Loại: MagicSword")
                    print(f"Cấp cường hóa: {ms.upgrade_level}")
                    print(f"Sát thương gốc: {ms.base_damage}")
                    print(f"Sức mạnh phép thuật: {ms.magic_power}")
                    print(f"Sát thương tổng: {ms.calculate_total_damage()}")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")

            case "4":
                print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
                    continue
                
                v1 = inventory[0]
                v2 = inventory[1]
                
                loai1 = "MagicSword" if isinstance(v1, MagicSword) else "Weapon"
                loai2 = "MagicSword" if isinstance(v2, MagicSword) else "Weapon"
                
                print("Vũ khí thứ nhất:")
                print(f"{v1.name} | Loại: {loai1} | Sát thương: {v1.calculate_total_damage()}\n")
                print("Vũ khí thứ hai:")
                print(f"{v2.name} | Loại: {loai2} | Sát thương: {v2.calculate_total_damage()}\n")
                
                if v1 > v2:
                    print(f"Kết quả: {v1.name} mạnh hơn {v2.name}.")
                elif v2 > v1:
                    print(f"Kết quả: {v2.name} mạnh hơn {v1.name}.")
                else:
                    print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")

            case "5":
                print("\n--- DUNG HỢP VŨ KHÍ ---")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
                    continue
                
                v1 = inventory[0]
                v2 = inventory[1]
                
                print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
                print(f"Vũ khí 1: {v1.name} | Cấp: {v1.upgrade_level} | Sát thương: {v1.calculate_total_damage()}")
                print(f"Vũ khí 2: {v2.name} | Cấp: {v2.upgrade_level} | Sát thương: {v2.base_damage} (base_damage)\n")
                
                # Thực hiện nạp chồng toán tử +
                new_weapon = v1 + v2
                
                # Xóa 2 vũ khí cũ khỏi kho đồ và chèn vũ khí mới vào đầu danh sách
                inventory.pop(0)
                inventory.pop(0)
                inventory.insert(0, new_weapon)
                
                print(">> Dung hợp vũ khí thành công!")
                print(f"Đã xóa khỏi kho: {v1.name}")
                print(f"Đã xóa khỏi kho: {v2.name}\n")
                print(f"Vũ khí mới: {new_weapon.name}")
                print("Loại: Weapon")
                print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
                print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")

            case "6":
                print("Thoát Lò Rèn. Hẹn gặp lại Anh hùng!")
                break
                
            case _:
                print("Lỗi: Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 6.")


if __name__ == "__main__":
    # Thử nghiệm chặn bẫy số 1: Trực tiếp chặn việc khởi tạo lớp trừu tượng Equipment
    try:
        e = Equipment()
    except TypeError:
        pass
        
    main()