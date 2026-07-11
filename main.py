def jumlahkan(num_1: int, num_2: int = 10):
    hasil_jumlah = num_1 + num_2
    return hasil_jumlah

class Angka:
    def __init__(self, number: int):
        self.number = number
        
    def add_new(self, other_num: int):
        jumlah_number_baru = jumlahkan(num_1=self.number, num_2=other_num)
        self.number = jumlah_number_baru