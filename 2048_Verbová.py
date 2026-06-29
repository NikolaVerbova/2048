import random
from tkinter import * 
from tkinter import messagebox

class Hracia_plocha():
    farbycisel={"2": "#635e59",
             "4": "#635e59",
             "8": "#f9f6f2",
             "16": "#f9f6f2",
             "32": "#f9f6f2",
             "64": "#f9f6f2",
             "128": "#f9f6f2",
             "256": "#f9f6f2",
             "512": "#635e59",
             "1024": "#f9f6f2",
             "2048": "#f9f6f2",
             "4096": "#f9f6f2",
             "8192": "#f9f6f2",} #farby čísel
    farbypozadia0={"2": "#eee4da",
             "4": "#ede0c8",
             "8": "#edc850",
             "16": "#edc53f",
             "32": "#f67c5f",
             "64": "#f65e3b",
             "128": "#edcf72",
             "256": "#edcc61",
             "512": "#f2b179",
             "1024": "#f59563",
             "2048": "#edc22e",
             "4096": "#d98211",
             "8192": "#d96111",} #oranžové farby pozadia 
    farbypozadia1={"2": "#d7e4f5",
             "4": "#c8d8e5",
             "8": "#50aed6",
             "16": "#3fbfed",
             "32": "#4e88d9",
             "64": "#3b7cf6",
             "128": "#46739c",
             "256": "#6197ed",
             "512": "#7982f2",
             "1024": "#6392f5",
             "2048": "#2e7ced",
             "4096": "#1e6ad9",
             "8192": "#114899",} #modré farby pozadia 
    farbypozadia2={"2": "#d4e5c8",
             "4": "#c0e8be",
             "8": "#5de887",
             "16": "#89e846",
             "32": "#5de55f",
             "64": "#4de03d",
             "128": "#5dba4a",
             "256": "#86e566",
             "512": "#8bd184",
             "1024": "#5dcf30",
             "2048": "#2da61f",
             "4096": "#15c908",
             "8192": "#0c7505",} #zelené farby pozadia 

    def __init__(self, x, y, z):
        self.okno=Tk()
        self.okno.title((str(y)+" Game"))
        self.velkost=x
        self.farba=z 
        self.hraciaplocha=Frame(self.okno,bg="#c1cdcd")#vytvori mriežku
        self.viditelnehodnoty=[]#matica hodnôt ktoré sa zobrazujú v mriežke
        self.mriezkahodnot=[[0]*self.velkost for i in range(self.velkost)] #matica hodnôt, ktorú upravujeme podľa stláčania šípok
        self.skore=0
        self.stlacenie=False
        self.zlucovanie=False
        self.posunutie=False
        for i in range(self.velkost):
            riadky=[]
            for j in range(self.velkost):
                l=Label(self.hraciaplocha,text="",bg="#838b8b",font=("arial",22,"bold"),width=4,height=2)
                l.grid(row=i,column=j,padx=7,pady=7)
                riadky.append(l)
            self.viditelnehodnoty.append(riadky)
        self.hraciaplocha.grid()
    def obratenie(self): #obráti poradie prvkov v každom riadku matice mriezkahodnot
        for ind in range(self.velkost):
            j=self.velkost-1
            i=0
            while(j>i):
                self.mriezkahodnot[ind][i],self.mriezkahodnot[ind][j]=self.mriezkahodnot[ind][j],self.mriezkahodnot[ind][i]
                j-=1
                i+=1
    def transponovanie(self): #transponuje maticu mriezkahodnot
        self.mriezkahodnot=[list(t)for t in zip(*self.mriezkahodnot)]
    def stlaceniemriezky(self): #odstráni všetky prázdne bunky v matici mriezkahodnot
        self.stlacenie=False
        pomocmriežka=[[0] *self.velkost for i in range(self.velkost)]
        for i in range(self.velkost):
            a=0
            for j in range(self.velkost):
                if self.mriezkahodnot[i][j]!=0:
                    pomocmriežka[i][a]=self.mriezkahodnot[i][j]
                    if a!=j:
                        self.stlacenie=True
                    a+=1
        self.mriezkahodnot=pomocmriežka
    def moznezjednotenie(self): #kontroluje, či existujú nejaké bunky, ktoré je možné zlúčiť
        for i in range(self.velkost):
            for j in range(self.velkost-1):
                if self.mriezkahodnot[i][j]==self.mriezkahodnot[i][j+1]:
                    return True
        for i in range(self.velkost-1):
            for j in range(self.velkost):
                if self.mriezkahodnot[i+1][j]==self.mriezkahodnot[i][j]:
                    return True
        return False
    def zluchodnoty(self): #sčituje susedné bunky rovnakej hodnoty v matici mriezkahodnot
        self.zlucovanie=False
        for i in range(self.velkost):
            for j in range(self.velkost-1):
                if self.mriezkahodnot[i][j]==self.mriezkahodnot[i][j+1] and self.mriezkahodnot[i][j]!=0:
                    self.mriezkahodnot[i][j] *=2
                    self.mriezkahodnot[i][j+1]=0
                    self.skore += self.mriezkahodnot[i][j]
                    self.zlucovanie = True
    def nahodnabunka(self): #náhodne vyberie prázdnu bunku v matici mriezkahodnot a umiestni do nej hodnotou 2
        bunky=[]
        for i in range(self.velkost):
            for j in range(self.velkost):
                if self.mriezkahodnot[i][j]==0:
                    bunky.append((i, j))
        vyber=random.choice(bunky)
        i=vyber[0]
        j=vyber[1]
        self.mriezkahodnot[i][j]=2
    def zafarby(self): #aktualizuje vizuálny vzhľad hry
        for i in range(self.velkost):
            for j in range(self.velkost):
                if self.mriezkahodnot[i][j]==0:
                    self.viditelnehodnoty[i][j].config(text="",bg="#838b8b")
                else:
                    if self.farba == 10:
                        self.viditelnehodnoty[i][j].config(text=str(self.mriezkahodnot[i][j]),
                        bg=self.farbypozadia0.get(str(self.mriezkahodnot[i][j])),
                        fg=self.farbycisel.get(str(self.mriezkahodnot[i][j])))
                    elif self.farba == 11:
                        self.viditelnehodnoty[i][j].config(text=str(self.mriezkahodnot[i][j]),
                        bg=self.farbypozadia1.get(str(self.mriezkahodnot[i][j])),
                        fg=self.farbycisel.get(str(self.mriezkahodnot[i][j])))
                    elif self.farba == 12:
                        self.viditelnehodnoty[i][j].config(text=str(self.mriezkahodnot[i][j]),
                        bg=self.farbypozadia2.get(str(self.mriezkahodnot[i][j])),
                        fg=self.farbycisel.get(str(self.mriezkahodnot[i][j])))


class Hra:
    def __init__(self,panelhry, x, y):
        self.panelhry=panelhry
        self.koniec=False
        self.vyhra=False
        self.velkost=x
        self.maxcislo=y
    def start(self): #vytvorí prvé 2 bunky a aktivuje hru
        self.panelhry.nahodnabunka()
        self.panelhry.nahodnabunka()
        self.panelhry.zafarby()
        self.panelhry.okno.bind("<Key>", self.stlacaniesipok)
        self.panelhry.okno.mainloop()
    
    def stlacaniesipok(self,event): #kontroluje, či má hra pokračovať a reaguje na stlačenia šípok
        if self.koniec or self.vyhra:
            return
        self.panelhry.stlacenie=False
        self.panelhry.zlucovanie=False
        self.panelhry.posunutie=False
        stlacenaklavesa=event.keysym
        if stlacenaklavesa=="Up":
            self.panelhry.transponovanie()
            self.panelhry.stlaceniemriezky()
            self.panelhry.zluchodnoty()
            self.panelhry.posunutie = self.panelhry.stlacenie or self.panelhry.zlucovanie
            self.panelhry.stlaceniemriezky()
            self.panelhry.transponovanie()
        elif stlacenaklavesa=="Down":
            self.panelhry.transponovanie()
            self.panelhry.obratenie()
            self.panelhry.stlaceniemriezky()
            self.panelhry.zluchodnoty()
            self.panelhry.posunutie = self.panelhry.stlacenie or self.panelhry.zlucovanie
            self.panelhry.stlaceniemriezky()
            self.panelhry.obratenie()
            self.panelhry.transponovanie()
        elif stlacenaklavesa=="Right":
            self.panelhry.obratenie()
            self.panelhry.stlaceniemriezky()
            self.panelhry.zluchodnoty()
            self.panelhry.posunutie= self.panelhry.stlacenie or self.panelhry.zlucovanie
            self.panelhry.stlaceniemriezky()
            self.panelhry.obratenie()
        elif stlacenaklavesa=="Left":
            self.panelhry.stlaceniemriezky()
            self.panelhry.zluchodnoty()
            self.panelhry.posunutie= self.panelhry.stlacenie or self.panelhry.zlucovanie
            self.panelhry.stlaceniemriezky()
        else:
            pass
        self.panelhry.zafarby()
        koniec=0
        for i in range(self.velkost):
            for j in range(self.velkost):
                if(self.panelhry.mriezkahodnot[i][j]==self.maxcislo):
                    koniec=1
                    break
        if(koniec==1): 
            self.vyhra=True
            sprava="Vyhral si! Tvoje scóre: "+str(self.panelhry.skore)
            messagebox.showinfo(str(self.maxcislo), message=sprava)
            return
        for i in range(self.velkost):
            for j in range(self.velkost):
                if self.panelhry.mriezkahodnot[i][j]==0:
                    koniec=1
                    break
        if not (koniec or self.panelhry.moznezjednotenie()):
            self.koniec=True
            sprava="Koniec hry! Tvoje scóre: "+str(self.panelhry.skore)
            messagebox.showinfo(str(self.maxcislo), message=sprava)
        if self.panelhry.posunutie:
            self.panelhry.nahodnabunka()
        self.panelhry.zafarby()

def Zacni(): #spracuje výber nastavení a spúšťa hru
    vybranamriežka=intvar1.get()
    vybranenajcislo=intvar2.get()
    vybranafarba=intvar3.get()
    if vybranamriežka==0:
        print("Musíš určiť veľkosť mriežky!")
    if vybranenajcislo==0:
        print("Musíš určiť maximálne dosiahnuteľné číslo v hre!")
    if vybranafarba==0:
        print("Musíš určiť farbu hry!")
    else:
        tk.destroy()
        panelhry=Hracia_plocha(vybranamriežka, vybranenajcislo, vybranafarba)
        hra2048=Hra(panelhry, vybranamriežka, vybranenajcislo)
        hra2048.start()

def Main(): #vytvorí okno nastavení
    global tk, intvar1, intvar2, intvar3
    tk=Tk()
    tk.geometry("450x430")
    tk.title("2048")
    nadpis=Label(tk,width=300, text = "Hra 2048", font =("Arial",18, "bold"))
    nadpis.pack()
    Text1=Text(tk, height=1, width=300, font="Arial 12",bg ="#edc850")
    Text1.insert(END,"Vyberte si veľkosť mriežky hry\n")
    Text1.pack()
    intvar1=IntVar()
    texty1=["3x3","4x4","5x5","6x6"]
    for i in range(len(texty1)):
        Radiobutton(tk, text=texty1[i], variable=intvar1, value=i+3,font="Arial 11").pack(anchor=W)
    Text2=Text(tk, height=1, width=300, font="Arial 12",bg = "#50aed6")
    Text2.insert(END, "Vyberte si maximálne dosiahnuteľné číslo v hre\n")
    Text2.pack()
    intvar2=IntVar()
    texty2=[1024,2048,4096,8192]
    for i in range(len(texty1)):
        Radiobutton(tk, text=str(texty2[i]), variable=intvar2, value=texty2[i],font="Arial 11").pack(anchor=W)
    Text3=Text(tk, height=1, width=300, font="Arial 12",bg = "#5de887")
    Text3.insert(END,"Vyberte si farebnú škálu\n")
    Text3.pack()
    intvar3=IntVar()
    texty3=["oranžová","modrá","zelená"]
    for i in range(len(texty3)):
        Radiobutton(tk, text=texty3[i], variable=intvar3, value=10+i,font="Arial 11").pack(anchor=W)
    button1=Button(tk, text ="Spustiť hru", command=Zacni)
    button1.pack()
    tk.mainloop()

if __name__ == "__main__":
    Main()