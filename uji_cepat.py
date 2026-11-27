from pakar.mesin_inferensi import diagnosa
print(diagnosa({"PM10": 120, "SO2": 10, "CO": 30, "O3": 40, "NO2": 15}))
print(diagnosa({"PM10": 30, "SO2": 5}))
print(diagnosa({}))