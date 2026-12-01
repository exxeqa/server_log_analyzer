from generator import logs_gen_menu
from parser import parser
from analyzer import analyzer
from statistics import code_stat_diagram, ping_stat_diagram

def start():
    while True:
        try:
            choose = int(input(f"choose mode\n1.Generate logs\n2.Logs parser\n3.Logs statistic\n4.Code statistic diagram\n5.Ping_stat_diagram\n6.Exit"))
            if choose == 1:
                logs_gen_menu()
                continue
            elif choose == 2:
                parser()
                continue
            elif choose == 3:
                analyzer()
                continue
            elif choose == 4:
                code_stat_diagram()
                continue
            elif choose == 5:
                ping_stat_diagram()
                continue
            elif choose == 6:
                break
            else:
                print("choose must be 1 - 6")
                continue
        except ValueError:
            print("Enter a number!")
            continue

start()