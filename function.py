from PyPDF2 import PdfReader
class function():

    def convertionPdfToTxt(self,document: str):
        reader = PdfReader(document+".pdf")
        texte = ""

        for page in reader.pages:
            texte += page.extract_text() or ""
    
        with open(document+".txt", "w", encoding="utf-8") as fichier:
            fichier.write(texte)
        print("Conversion terminée !")

    def CompteCaracteresTxt(self,document:str):
        caracteres = {}
        with open(document+".txt", "r", encoding="utf-8") as fichier:
            for caractere in fichier.read():
                caractere = caractere.lower()
                if caractere in caracteres:
                    caracteres[caractere] += 1
                else:
                    caracteres[caractere] = 1

        return caracteres
                 
