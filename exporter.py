import csv

header = ["Port", "Service","Risk", "Status","Banner"]
def export_csv(results):

    try:
     with open(r"results/Ports.csv", "w", newline="") as file:
         writer = csv.DictWriter(file, fieldnames= header)

         writer.writeheader()
         writer.writerows(results)
    except FileNotFoundError:
       print("Dirctory not found, please create the requiered file and TRY AGAIN.")

        
        