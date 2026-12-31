
#!/usr/bin/env python3
"""
f-Orbital Electronic Configuration Analysis

Calculates nominal f-electron configurations
and visualizes their occupancy.

This is an atomic electron-counting utility,
not a DFT orbital population analysis.
"""

import matplotlib.pyplot as plt


ELEMENTS = {
    "Ce3+": 1,
    "Pr3+": 2,
    "Nd3+": 3,
    "Sm3+": 5,
    "Eu3+": 6,
    "Gd3+": 7,
    "Tb3+": 8,
    "Dy3+": 9,
    "Ho3+": 10,
    "Er3+": 11,
    "Tm3+": 12,
    "Yb3+": 13,
    "Lu3+": 14
}


def analyze_f_occupancy():

    labels = list(ELEMENTS.keys())

    occupancy = list(ELEMENTS.values())

    print("Lanthanide f-electron configurations")
    print("------------------------------------")

    for element, electrons in ELEMENTS.items():

        print(
            f"{element}: 4f^{electrons}"
        )

    return labels, occupancy


def plot_f_occupancy(labels, occupancy):

    plt.figure(figsize=(10, 5))

    plt.bar(labels, occupancy)

    plt.xlabel("Lanthanide oxidation state")
    plt.ylabel("Nominal 4f electron count")

    plt.title("Lanthanide 4f Electron Occupancy")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        "output/lanthanide_f_occupancy.png",
        dpi=300
    )

    plt.show()


if __name__ == "__main__":

    labels, occupancy = analyze_f_occupancy()

    plot_f_occupancy(labels, occupancy)
