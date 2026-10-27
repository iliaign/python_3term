import sys

name_file = input()


def colvo_chisel():
    max_chisel = 0
    max_summ = -1  
    stroka = []
    try:
        with open(name_file) as f:
            for line in f:
                a = line.split()
                if len(a) > max_chisel:
                    stroka = a
                    max_chisel = len(a)
                    max_summ = sum(int(i) for i in a)
                elif len(a) == max_chisel:
                    current_summ = sum(int(i) for i in a)
                    if current_summ > max_summ:
                        stroka = a
                        max_summ = current_summ
        
        return max_summ

    except:
        return 0

print(colvo_chisel())