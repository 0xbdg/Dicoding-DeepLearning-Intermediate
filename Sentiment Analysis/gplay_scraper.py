import csv

from google_play_scraper import reviews,Sort

TOTAL = 10001

hasil, _ = reviews(
    'com.mobile.legends',
    lang='en', 
    country='id', 
    count=TOTAL,
    sort=Sort.NEWEST
)

data = []

for i in range(1,TOTAL):
    data.append([hasil[i]["userName"],hasil[i]["content"],hasil[i]["score"]])

with open("ulasan_game_mobilelegend.csv", "w", newline='') as data_ulasan:
    header = ["Nama_Pengguna","Ulasan", "Rating"]
    tambah = csv.writer(data_ulasan)
    tambah.writerow(header)
    tambah.writerows(data)

print("data berhasil di ambil")
