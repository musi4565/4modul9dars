# #1
# import math
# son = 25
# son1 = math.sqrt(son)
# print(son1)
# #2
# import random
# sonlar = ["Nurmuhammad","Muhammadali","Asadbek","Hojiakbar","Muslima"]
# print(random.choice(sonlar))
# #3
# import datetime

# hozir = datetime.datetime.now()
# son = list(map(int, input("Tug\'ilgan yilingiz, oyingiz va kuningizni kiriting (yyyy-oo-kk): ").split("-")))

# tugulgan_yil, tugulgan_oy, tugulgan_kun = son
# hozir_yil, hozir_oy, hozir_kun = hozir.year, hozir.month, hozir.day

# if tugulgan_oy > hozir_oy:
#     print(hozir_yil - tugulgan_yil - 1)
# elif tugulgan_oy == hozir_oy and tugulgan_kun > hozir_kun:
#     print(hozir_yil - tugulgan_yil - 1)
# else:
#     print(hozir_yil - tugulgan_yil)
# #4
# import os
# papka = "main"
# print(os.mkdir(papka))
# #5
# import sys
# print(sys.version)

