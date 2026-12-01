import matplotlib.pyplot as plt
import ast
from analyzer import analyzer

def code_stat_diagram():
    analyzer()

    with open(r"C:\server_log_analyzer\data\statistic.txt", "r") as file:
        logs_stat = file.readlines()
        logs_stat = logs_stat[0]

    logs_stat = ast.literal_eval(logs_stat)

    summa = sum(logs_stat.values())

    codes = {}
    for key, value in logs_stat.items():
        codes[key] = round(value / summa * 100, 2)

    sorted_codes = dict(sorted(codes.items(), key=lambda item: item[1], reverse=True))

    codes_diagram = [f"Code {k}" for k in sorted_codes.keys()]
    percents = list(sorted_codes.values())

    cmap = plt.get_cmap('tab20')
    colors = [cmap(i) for i in range(len(codes_diagram))]

    fig, ax = plt.subplots(figsize=(10, 10), facecolor='#000000')
    ax.set_facecolor('#000000')

    wedges, texts, autotexts = ax.pie(
        percents,
        labels=codes_diagram,
        colors=colors,
        autopct='%1.0f%%',
        startangle=90,
        pctdistance=0.75,
        labeldistance=1.1,
        wedgeprops={'edgecolor': '#1e1e1e', 'linewidth': 1},
        textprops={'color': 'white', 'fontsize': 14}
    )

    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_weight('bold')
        autotext.set_fontsize(12)

    ax.set_title('Response codes', fontsize=18, color='white', pad=20, weight='bold')
    ax.axis('equal')

    plt.tight_layout()
    plt.show()


def ping_stat_diagram():
    analyzer()

    with open(r"C:\server_log_analyzer\data\statistic.txt", "r") as file:
        logs_stat = file.readlines()
        logs_stat = logs_stat[2]

    logs_stat = ast.literal_eval(logs_stat)

    summa = sum(logs_stat.values())

    pings = {}
    for key, value in logs_stat.items():
        pings[key] = round(value / summa * 100, 2)

    sorted_pings = dict(sorted(pings.items(), key=lambda item: item[1], reverse=True))

    ping_diagram = [f"Ping diapason {k}" for k in sorted_pings.keys()]
    percents = list(sorted_pings.values())

    cmap = plt.get_cmap('tab20')
    colors = [cmap(i) for i in range(len(ping_diagram))]

    fig, ax = plt.subplots(figsize=(10, 10), facecolor='#000000')
    ax.set_facecolor('#000000')

    wedges, texts, autotexts = ax.pie(
        percents,
        labels=ping_diagram,
        colors=colors,
        autopct='%1.0f%%',
        startangle=90,
        pctdistance=0.75,
        labeldistance=1.1,
        wedgeprops={'edgecolor': '#1e1e1e', 'linewidth': 1},
        textprops={'color': 'white', 'fontsize': 14}
    )

    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_weight('bold')
        autotext.set_fontsize(12)

    ax.set_title('Ping diapasons', fontsize=18, color='white', pad=20, weight='bold')
    ax.axis('equal')

    plt.tight_layout()
    plt.show()
