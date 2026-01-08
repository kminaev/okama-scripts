import cbrapi as cbr
def main():
    ruonia = cbr.get_ruonia_index()
    ruonia.to_csv("RUONIA.csv")
    
    #print(cbr.get_currencies_list())


if __name__ == "__main__":
    main()