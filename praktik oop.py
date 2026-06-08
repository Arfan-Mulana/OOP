# Hasil Praktik Mahardika Arfuri


from abc import ABC, abstractmethod

class Kucing:
    def __init__(self, nama, warna):
        self.nama = nama
        self.warna = warna

    def suara(self):
        return f"{self.nama} berkata: Meow!"

kucing1 = Kucing("Luna", "Putih")
kucing2 = Kucing("Garfield", "Oranye")

print(kucing1.nama)
print(kucing2.suara())

class Hewan:
    def makan(self):
        print("Hewan ini sedang makan.")

class Burung(Hewan):
    def terbang(self):
        print("Burung sedang terbang.")

beo = Burung()
beo.makan()
beo.terbang()

class AkunBank:
    def __init__(self, saldo):
        self.__saldo = saldo

    def cek_saldo(self):
        return self.__saldo

    def setor(self, jumlah):
        if jumlah > 0:
            self.__saldo += jumlah

rekening = AkunBank(1000)
rekening.setor(500)
print(rekening.cek_saldo())

class Anjing:
    def suara(self):
        return "Guk Guk!"

def tes_suara(hewan):
    print(hewan.suara())

hewan1 = Anjing()
hewan2 = Kucing("Garfield", "Oranye")

tes_suara(hewan1)
tes_suara(hewan2)

class Kendaraan(ABC):
    @abstractmethod
    def bergerak(self):
        pass

class Mobil(Kendaraan):
    def bergerak(self):
        print("Berjalan dengan roda")

class Kapal(Kendaraan):
    def bergerak(self):
        print("Berlayar di air")

m = Mobil()
m.bergerak()

class TombolInterface(ABC):
    @abstractmethod
    def tekan(self):
        pass

class TombolMerah(TombolInterface):
    def tekan(self):
        print("Sistem Dimatikan!")

class TombolHijau(TombolInterface):
    def tekan(self):
        print("Sistem Dinyalakan!")

class Hero:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.__hp = hp
        self.attack_power = attack_power

    @property
    def hp(self):
        return self.__hp

    @hp.setter
    def hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")

    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    def diserang(self, damage):
        self.hp -= damage
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}")

class Mage(Hero):
    def __init__(self, name, hp, attack_power, mana):
        super().__init__(name, hp, attack_power)
        self.mana = mana

    def info(self):
        print(f"{self.name} [Mage] | HP: {self.hp} | Mana: {self.mana}")

    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2)
        else:
            print(f"{self.name} gagal skill! Mana tidak cukup.")

hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)

print("\n--- Pertarungan Dimulai ---")
hero1.serang(hero2)
hero2.serang(hero1)

print("\n--- Update Class Hero ---")
eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)

eudora.info()
eudora.serang(balmond)
eudora.skill_fireball(balmond)

hero1.hp = -50
print(hero1.hp)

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

class GameMonster(GameUnit):
    def __init__(self, jenis):
        self.jenis = jenis

    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target}!")

    def info(self):
        print(f"Saya adalah Monster: {self.jenis}")

h = GameHero("Alucard")
m = GameMonster("Serigala")

h.info()
m.info()

class BattleHero:
    def __init__(self, nama):
        self.nama = nama

    def serang(self):
        print("Hero menyerang dengan tangan kosong.")

class BattleMage(BattleHero):
    def serang(self):
        print(f"{self.nama} (Mage) menembakkan Bola Api! Boom!")

class Archer(BattleHero):
    def serang(self):
        print(f"{self.nama} (Archer) memanah dari jauh! Jleb!")

class Fighter(BattleHero):
    def serang(self):
        print(f"{self.nama} (Fighter) memukul dengan pedang! Slash!")

pasukan = [
    BattleMage("Eudora"),
    Archer("Miya"),
    Fighter("Zilong"),
    BattleMage("Gord")
]

print("--- PERANG DIMULAI ---")
for pahlawan in pasukan:
    pahlawan.serang()