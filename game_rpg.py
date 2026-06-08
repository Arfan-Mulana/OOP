from random import random

class Jurus:
    def __init__(self, nama: str, damage_multiplier: float, energy_cost: int):
        self.nama = nama
        self.damage_multiplier = damage_multiplier
        self.energy_cost = energy_cost
        
    def info(self):
        print(f"Jurus: {self.nama} | Damage Multiplier: {self.damage_multiplier} | Energy Cost: {self.energy_cost}")

class Shimotsuki(Jurus):
    def __init__(self, pengguna):
        super().__init__("Shimotsuki", 1.0, 20)
        self.pengguna = pengguna
    
    def cast(self, lawan):
        """Gunakan jurus Shimotsuki dengan critical chance"""
        if self.pengguna.energy < self.energy_cost:
            print(f"{self.pengguna.name} tidak memiliki energy cukup! Energy: {self.pengguna.energy}/{self.energy_cost}")
            return
        
        self.pengguna.energy -= self.energy_cost
        print(f"{self.pengguna.name} menggunakan jurus {self.nama} pada {lawan.name}!")
        
        if lawan.shimotsuki_stack < 10:
            lawan.shimotsuki_stack += 1
        
        pengurangan_def = lawan.Def * (0.02 * lawan.shimotsuki_stack)
        print(f"Defense {lawan.name} berkurang sebesar {pengurangan_def:.2f} (Stack: {lawan.shimotsuki_stack}/10)")
        
        # Cek critical hit
        damage_multiplier = 1.0
        if random() < self.pengguna.critRate:
            damage_multiplier = 1 + self.pengguna.critDmg
            print(f"CRITICAL HIT!")
        
        # Serang dengan penetrasi
        attack_final = self.pengguna.attack * damage_multiplier
        penetrasi_value = attack_final * self.pengguna.pen
        defense_efektif = max(0, (lawan.Def - pengurangan_def) - penetrasi_value)
        damage_akhir = max(0, attack_final - defense_efektif)
        
        print(f"Penetrasi: {penetrasi_value} | Defense Efektif: {defense_efektif:.2f}")
        print(f"Damage Akhir: {damage_akhir:.2f}")
        lawan.diserang(damage_akhir)
            
class Agent:
    def __init__(self, name:str, hp:int, attack:int, critRate:float, critDmg: float, energy:int, Def:int, Pen:float, energyRgn: float):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.critRate = critRate
        self.critDmg = critDmg
        self.energy = energy
        self.Def = Def
        self.pen = Pen
        self.energyRgn = energyRgn
        self.shimotsuki_stack = 0
        
    
        
    def info(self):
        print(f" Agent: {self.name} \n HP: {self.hp} | Attack: {self.attack} |\n Critical Rate: {self.critRate} | Critical Damage: {self.critDmg} |\n Energy: {self.energy} | Defense: {self.Def} |\n Penetration: {self.pen} | Energy Regen: {self.energyRgn}\n")
        
    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        penetrasi_value = self.attack * self.pen
        defense_efektif = max(0, lawan.Def - penetrasi_value)
        damage_akhir = max(0, self.attack - defense_efektif)
        print(f"Penetrasi: {penetrasi_value} | Defense Efektif: {defense_efektif}")
        print(f"Damage Akhir: {damage_akhir}")
        lawan.diserang(damage_akhir)
    
    def diserang(self, damage):
        damage_terima = max(0, damage - self.Def)
        self.hp -= damage_terima
        print(f"{self.name} terkena damage {damage}. Defense: {self.Def} | Damage Terima: {damage_terima}. Sisa HP: {self.hp}")
        
    def heal(self, amount):
        self.hp += amount
        print(f"{self.name} sembuh sebesar {amount}. HP sekarang: {self.hp}")

    def critical_hit(self, lawan):
        if random() < self.critRate:
            crit_damage = self.attack * (1 + self.critDmg)
            print(f"CRITICAL HIT! {self.name} menyerang {lawan.name}!")
            penetrasi_value = crit_damage * self.pen
            defense_efektif = max(0, lawan.Def - penetrasi_value)
            damage_akhir = max(0, crit_damage - defense_efektif)
            print(f"Critical Damage: {crit_damage} | Penetrasi: {penetrasi_value} | Defense Efektif: {defense_efektif}")
            print(f"Damage Akhir: {damage_akhir}")
            lawan.diserang(damage_akhir)
        else:
            self.serang(lawan)
    
    def energy_regen(self):
        energy_terima = self.energyRgn
        self.energy += energy_terima
        print(f"{self.name} mendapatkan energy regen sebesar {energy_terima}. Energy sekarang: {self.energy}")
        
        
Billy = Agent('Billy', 2000, 10, 0.1, 0.5, 100, 10, 0.05, 1)
Billy.info() 
Hoshimi = Agent('Hoshimi', 3500, 20, 0.7, 5, 100, 12, 0.3, 1.5)
Hoshimi.info()
Hoshimi.serang(Billy)
Billy.diserang(50)
Billy.info()
Hoshimi.info()
Billy.serang(Hoshimi)
Hoshimi.diserang(20)
Billy.info()
Hoshimi.info()
Hoshimi.critical_hit(Billy)
Hoshimi.serang(Billy)
Billy.diserang(100)
Billy.info()
Hoshimi.info()

shimotsuki = Shimotsuki(Hoshimi)
shimotsuki.info()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
Hoshimi.energy_regen()
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)
shimotsuki.cast(Billy)