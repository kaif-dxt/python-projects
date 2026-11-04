
import csv


employee=[["Name", "Age", "Job"], 
          ["Albaik", 47 , "CEO"],
          ["Mansib", 18 , "Unemployed"],
          ["Hellcat", 90, "Dead"]]


file_path="C:/Users/ASUS/Desktop/output.csv"
try:
    with open(file_path,"w", newline="")as file:
        writer=csv.writer(file)
        for row in employee:
            writer.writerow(row)
        print(f"csv file '{file_path}' was created")
except FileExistsError:
    print("That file already exists!")

