import zipfile
from sales import sales_list


def backup_sales():
    if len(sales_list) == 0:
        print("No sales to backup.")
    else:
        with open("sales.txt", "w") as f:
            for s in sales_list:
                f.write(s + "\n")

        with zipfile.ZipFile(
            "sales_backup.zip", "w", zipfile.ZIP_DEFLATED
        ) as z:
            z.write("sales.txt")

        print("Backup saved in sales_backup.zip")
