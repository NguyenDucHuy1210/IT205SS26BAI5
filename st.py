from abc import ABC, abstractmethod

class Weapon(ABC):
    """Lớp trừu tượng nền tảng cho mọi loại vũ khí trong game."""
    
    def __init__(self, weapon_id: str, name: str, base_damage: int):
        self.weapon_id = weapon_id
        self.name = name
        self.base_damage = base_damage

    @abstractmethod
    def calculate_total_damage(self) -> float:
        """Phương thức trừu tượng tính toán sát thương thực tế sau khi áp dụng hiệu ứng."""
        pass

    def __add__(self, other):
        """
        Nạp chồng toán tử '+' phục vụ tính năng Rèn Đúc (Forge) hoặc Tính Tổng.
        - Nếu cộng 2 vũ khí cùng loại: Tạo ra một vũ khí nâng cấp (Cộng dồn chỉ số).
        - Nếu cộng với một số (int, float): Phục vụ cho hàm tính tổng sát thương kho đồ sum().
        """
        if isinstance(other, Weapon):
            if type(self) != type(other):
                raise TypeError("Chỉ có thể rèn đúc/dung hợp 2 vũ khí thuộc cùng một phân loại!")
            
            new_id = f"FORGED_{self.weapon_id}_{other.weapon_id}"
            new_name = f"{self.name} {other.name} [Tối Thượng]"
            new_base_damage = self.base_damage + other.base_damage

            return type(self)(new_id, new_name, new_base_damage)
            
        elif isinstance(other, (int, float)):
            return self.calculate_total_damage() + other
            
        return NotImplemented

    def __radd__(self, other):
        """Hỗ trợ toán tử cộng đảo ngược để hàm sum() hoạt động hoàn hảo."""
        return self.__add__(other)

class IronSword(Weapon):
    """Kiếm Sắt: Sát thương tăng thêm dựa trên hệ số sắc bén vật lý."""
    
    def __init__(self, weapon_id: str, name: str, base_damage: int, sharpness: float):
        super().__init__(weapon_id, name, base_damage)
        self.sharpness = sharpness  

    def calculate_total_damage(self) -> float:
        return self.base_damage * self.sharpness


class MagicStaff(Weapon):
    """Gậy Phép: Sát thương bùng nổ phụ thuộc vào lượng năng lượng ma pháp tích tụ."""
    
    def __init__(self, weapon_id: str, name: str, base_damage: int, mana_bonus: int):
        super().__init__(weapon_id, name, base_damage)
        self.mana_bonus = mana_bonus  

    def calculate_total_damage(self) -> float:
        return self.base_damage + self.mana_bonus


class CursedBow(Weapon):
    """Cung Nguyền Rủa: Sức mạnh cực đại nhưng phải đánh đổi bằng việc tự tổn hao máu."""
    
    def __init__(self, weapon_id: str, name: str, base_damage: int, curse_multiplier: float):
        super().__init__(weapon_id, name, base_damage)
        self.curse_multiplier = curse_multiplier  

    def calculate_total_damage(self) -> float:
        return self.base_damage * self.curse_multiplier

class BlacksmithInventory:
    """Hệ thống kho đồ quản lý và vận hành vũ khí bằng tính Đa Hình."""
    
    def __init__(self):
        self.slots = []

    def add_weapon(self, weapon: Weapon):
        """Thêm vũ khí vào kho đồ."""
        if isinstance(weapon, Weapon):
            self.slots.append(weapon)
            print(f"[Kho đồ]: Đã tiếp nhận vũ khí '{weapon.name}' vào hệ thống.")
        else:
            print("[Lỗi]: Vật phẩm không đúng quy chuẩn vũ khí RPG!")

    def get_total_inventory_damage(self) -> float:
        """Tính tổng sát thương của cả kho đồ mà không dùng bất kỳ lệnh if-else nào."""
        return sum(self.slots)

    def display_inventory(self):
        """Hiển thị bảng thống kê chi tiết kho vũ khí hiện tại."""
        print("\n" + "="*70)
        print(f"{'MÃ SỐ':<15} | {'TÊN VŨ KHÍ':<30} | {'SÁT THƯƠNG THỰC TẾ':<15}")
        print("="*70)
        for w in self.slots:
            print(f"{w.weapon_id:<15} | {w.name:<30} | {w.calculate_total_damage():<15,.1f} Pts")
        print("="*70)
        print(f"🔥 TỔNG SỨC MẠNH TẤN CÔNG CỦA KHO VŨ KHÍ: {self.get_total_inventory_damage():,.1f} Pts\n")



if __name__ == "__main__":
    print("=== KHỞI CHẠY HỆ THỐNG RÈN ĐÚC & QUẢN LÝ KHO VŨ KHÍ RPG ===\n")

    rikkei_forge = BlacksmithInventory()

    sword_1 = IronSword("SWD_01", "Kiếm Gỉ Sét", base_damage=50, sharpness=1.1)
    sword_2 = IronSword("SWD_02", "Đoản Kiếm Thép", base_damage=70, sharpness=1.3)
    staff = MagicStaff("STF_01", "Gậy Cổ Đại", base_damage=100, mana_bonus=45)
    bow = CursedBow("BOW_01", "Cung Diệt Vong", base_damage=120, curse_multiplier=1.6)

    rikkei_forge.add_weapon(sword_1)
    rikkei_forge.add_weapon(staff)
    rikkei_forge.add_weapon(bow)

    rikkei_forge.display_inventory()

    print("=== TIẾN HÀNH RÈN ĐÚC NÂNG CẤP VŨ KHÍ ===")
    print(f"Tiến hành dung hợp {sword_1.name} + {sword_2.name}...")
    
    ultimate_sword = sword_1 + sword_2
    
    rikkei_forge.add_weapon(ultimate_sword)

    rikkei_forge.display_inventory()

    print("=== KIỂM TRA ĐỘ AN TOÀN TRƯỚC BẪY DỮ LIỆU ===")
    try:
        print(f"Thử nghiệm dung hợp sai quy chuẩn: Kiếm Sắt + Gậy Phép...")
        chaos_weapon = sword_1 + staff
    except TypeError as e:
        print(f" Chặn đứng lỗi thành công! Hệ thống báo lỗi bảo mật: {e}")