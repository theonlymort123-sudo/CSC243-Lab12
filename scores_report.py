# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 15:40:17 2026

@author: Administrator
"""

try:
    with open("scores.txt", "r") as file:
        lines = file.readlines()
        count = 0
        karim_score = 0
        for line in lines:
            data = line.strip().split(",")
            try:
                score = int(data[1])
                count += 1
                if data[0] == "Karim":
                    karim_score = score
            except ValueError:
                print("Invalid score")
        print(karim_score)
        print(count)

except FileNotFoundError:
    print("File not found.")

records = []

with open("scores.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")

        if len(data) == 2 and data[1].isdigit():
            name = data[0]
            score = int(data[1])
            records.append([name, score])

updated = []

for record in records:
    name = record[0]
    score = record[1]
    if name == "Maya":
        score = 88
    if name != "Nour":
        updated.append([name, score])

with open("scores.txt", "w") as file:
    for record in updated:
        file.write(record[0] + "," + str(record[1]) + "\n")

with open("pass.txt", "w") as file:
    for record in updated:
        if record[1] >= 60:
            file.write(record[0] + "\n")
