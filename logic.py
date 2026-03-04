import sqlite3
from config import DATABASE # Config dosyasından veri tabanı ismini alıyoruz

class DB_Manager:
    def __init__(self, database):
        self.database = database
        self.create_tables()

    def create_tables(self):
        conn = sqlite3.connect(self.database)
        with conn:
            # Yemek tarifleri tablosunu oluşturuyoruz
            conn.execute('''CREATE TABLE IF NOT EXISTS tarifler (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                yemek_adi TEXT NOT NULL,
                                malzemeler TEXT NOT NULL,
                                hazirlanis TEXT NOT NULL,
                                sure_dk INTEGER
                            )''')
        conn.close()

    def varsayilan_verileri_yukle(self):
        # Tablo boş mu kontrol et
        mevcut = self.__select_data("SELECT count(*) FROM tarifler")[0][0]
        
        if mevcut == 0:
            sql = 'INSERT INTO tarifler (yemek_adi, malzemeler, hazirlanis, sure_dk) VALUES (?, ?, ?, ?)'
            veriler = [
                ('Mercimek Çorbası', 'Mercimek, Soğan, Havuç', 'Sebzeleri haşla ve blenderdan geçir.', 30),
                ('Karnıyarık', 'Patlıcan, Kıyma, Soğan, Salça', 'Patlıcanları kızart, iç harcı ekle ve fırınla.', 45),
                ('Pirinç Pilavı', 'Pirinç, Tereyağı, Su', 'Pirinçleri kavur ve sıcak su ekleyerek demle.', 20),
                ('Menemen', 'Yumurta, Domates, Biber', 'Biber ve domatesi pişirip yumurtaları kır.', 15)
            ]
            self.__executemany(sql, veriler)
            print("4 varsayılan tarif başarıyla eklendi.")

    def __executemany(self, sql, data):
        conn = sqlite3.connect(self.database)
        with conn:
            conn.executemany(sql, data)
            conn.commit()
        conn.close()

    def __select_data(self, sql, data=tuple()):
        conn = sqlite3.connect(self.database)
        with conn:
            cur = conn.cursor()
            cur.execute(sql, data)
            return cur.fetchall()

if __name__ == '__main__':
    # Config'den gelen DATABASE değişkeni ile başlatıyoruz
    manager = DB_Manager(DATABASE)
    
    # Varsayılan 4 tarifi ekliyoruz
    manager.varsayilan_verileri_yukle()
