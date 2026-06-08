# Hasil Praktik Dean Gavrilla Azora Pribadi


from abc import ABC, abstractmethod

class Hero:
    def __init__(self, nama, hp_awal, attack_power):
        self.nama = nama
        self.__hp = hp_awal
        self.attack_power = attack_power

    def info(self):
        print(f"{self.nama} | HP: {self.get_hp()} | ATK: {self.attack_power}")

    def serang(self):
        print(f"{self.nama} menyerang!")

    # GETTER: Cara resmi melihat HP
    def get_hp(self):
        return self.__hp

    # SETTER: Cara resmi mengubah HP (dengan validasi)
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0  # HP tidak boleh negatif
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def diserang(self, damage):
        # Kita pakai setter/getter bahkan di dalam class sendiri agar aman
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.get_hp()}")

class Mage(Hero):
    def __init__(self, nama):
        super().__init__(nama, 80, 30)  # HP & ATK default
        self.mana = 100

    def info(self):
        print(f"{self.nama} [Mage] | HP: {self.get_hp()} | Mana: {self.mana}")

    # Mage punya skill khusus
    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.nama} menggunakan Fireball ke {lawan.nama}!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2)  # Damage 2x lipat
        else:
            print(f"{self.nama} gagal skill! Mana tidak cukup.")

class GameUnit(ABC):
    @abstractmethod
    def serang(self, target):
        pass

    @abstractmethod
    def info(self):
        pass

class GameHero(GameUnit):
    def __init__(self, nama):
        self.nama = nama

    def serang(self, target):
        print(f"Hero {self.nama} menebas {target}!")

    def info(self):
        print(f"Saya adalah Hero: {self.nama}")

class Monster(GameUnit):
    def __init__(self, jenis):
        self.jenis = jenis

    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target}!")

    def info(self):
        print(f"Saya adalah Monster: {self.jenis}")

class Archer(Hero):
    def __init__(self, nama):
        super().__init__(nama, 100, 25)  # HP & ATK default untuk Archer

    def serang(self):
        print(f"{self.nama} (Archer) memanah dari jauh! Jleb!")

class Fighter(Hero):
    def __init__(self, nama):
        super().__init__(nama, 150, 20)  # HP & ATK default untuk Fighter

    def serang(self):
        print(f"{self.nama} (Fighter) memukul dengan pedang! Slash!")

# -- Uji Coba --
hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)

hero1.set_hp(-50)       # Coba set negatif
print(hero1.get_hp())   # Output: 0 (Karena dicegat oleh logika Setter)

print("\n--- Pertarungan Dimulai ---")
hero1.info()
hero2.info()
hero1.serang()  # Layla menyerang
hero2.serang()  # Zilong menyerang

print("\n--- Update Class Hero ---")
eudora = Mage("Eudora")
balmond = Hero("Balmond", 200, 10)

eudora.info()
eudora.serang()       # Serangan biasa (warisan dari Hero)
eudora.skill_fireball(balmond)  # Skill khusus Mage

print(f"Mencoba akses paksa: {hero1._Hero__hp}")  # type: ignore

h = GameHero("Alucard")
m = Monster("Serigala")

h.info()
m.info()

# -- Penerapan Polymorphism --
# Kita punya daftar hero campuran
pasukan = [
    Mage("Eudora"),
    Archer("Miya"), 
    Fighter("Zilong"), 
    Mage("Gord")
]

print("--- PERANG DIMULAI ---")

# Satu perintah loop, tapi respon berbeda-beda (Polymorphism)
for pahlawan in pasukan:
    pahlawan.serang()
