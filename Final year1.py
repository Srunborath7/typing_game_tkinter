from words import words
from tkinter import*
import random
from tkinter import messagebox
main=Tk()
main.geometry('900x600+400+100')
main.configure(bg='slategray3')
Ph=PhotoImage(file="Typing_icon.png")
main.iconphoto(False,Ph)
main.title('typing')
main.resizable(0,0)
def slider():
    global count,sliderwords
    text="Welcom to Typing Speed Game "
    if count >= len (text):
        count=0
        sliderwords=''
    sliderwords+=text[count]
    count+=1
    fontlabel.configure(text=sliderwords)
    fontlabel.after(150,slider)

'''===========End block Slider==========='''

def time():
    global timer,score,miss

    if timer>11:
        pass
    else:
        timerlabelcount.configure(fg='Blue')
    if timer>0:
        timer-=1
        timerlabelcount.configure(text=timer)
        timerlabelcount.after(1000,time)
    else:
        gameinstuction.configure(text=' Hit={} | Miss={} | Total Score={} '.format(score,miss,score-miss))
        rr=messagebox.askretrycancel('Notification','Do You Want Play Again!!!')
        if rr==True:
            score=0
            miss=0
            timer=120
            timerlabelcount.configure(text=timer)
            wordlabel.configure(text=words[0])
            scorelabelcount.configure(text=score)
            wordentry.delete(0,END)

'''=========End Block Created time==========='''

def startgame(event):
    global score,miss
    if timer==120:
        time()
    gameinstuction.configure(text='')
    startlabel.configure(text='')
    if wordentry.get()==wordlabel['text']:
        score+=1
        scorelabelcount.configure(text=score)
    else:
        miss+=1
    random.shuffle(words)
    wordlabel.configure(text=words[0])
    wordentry.delete(0,END)
'''===========End Block Start game============'''

score=0
miss=0
timer=120
count=0
sliderwords=''

#created slider
fontlabel=Label(main,text='',font=('airal',25,'italic bold'),bg='slategray3',fg='Blue',width=40)
fontlabel.place(x=10,y=10)
slider()

#created startLabel
startlabel=Label(main,text=' University Of Puthisastra ',font=('airal',30,'italic bold'),bg='slategray3',fg='white')
startlabel.place(x=200,y=50)
random.shuffle(words)

#Block Words
wordlabel=Label(main,text=words[0],font=('airal',45,'italic bold'),bg='slategray3',fg='green')
wordlabel.place(x=350,y=100)

#score Label
scorelabel=Label(main,text='You Score',font=('airal',25,'italic bold'),bg='slategray3',fg='red')
scorelabel.place(x=20,y=300)

#score count
scorelabelcount=Label(main,text=score,font=('airal',25,'italic bold'),bg='slategray3',fg='blue')
scorelabelcount.place(x=100,y=380)

#timelabel
timerlabel=Label(main,text='Time Left:',font=('airal',25,'italic bold'),bg='slategray3',fg='red')
timerlabel.place(x=650,y=300)

#timer count
timerlabelcount=Label(main,text=timer,font=('airal',25,'italic bold'),bg='slategray3',fg='blue')
timerlabelcount.place(x=700,y=380)
#gameinstrution
gameinstuction=Label(main,text='Typing the Word and hit enter button',font=('airal',25,'italic bold'),bg='slategray3',fg='black')
gameinstuction.place(x=180,y=500)

#Created wordentry
wordentry=Entry(main,font=('airal',25,'italic bold'),bd=10,justify='center')
wordentry.place(x=250,y=230)
wordentry.focus_set()

main.bind("<Return>",startgame)
main.mainloop()