from comparator import confronta_file, stampa_risultati

def main():
    file1 = r"C:\Projects\file1.csv"
    file2 = r"C:\Projects\file2.csv"

    risultati = confronta_file(file1, file2)
    stampa_risultati(risultati, file1, file2)

if __name__ == "__main__":
    main()
