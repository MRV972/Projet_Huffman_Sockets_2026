from function import function
class main():
    function = function()

    function.convertionPdfToTxt("Histoire_yole_Man_Ninon")

    tab = function.CompteCaracteresTxt("Histoire_yole_Man_Ninon")

    for caractere,nombre in tab.items():
        print(f"{caractere} : {nombre}")
