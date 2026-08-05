# I made a dictionary which contains the first 118 elements of the periodic table, it contains all the required information to find the composition namely: the symbol, name, atomic/molar mass, and the valencies
# The steps that you need to take to find the molecular formula of a compound is as follows

'''
  1. Recieve the percentage of each element in the sample
  2. Find the number of moles present of each element
  3. Find mole ratios of each mole to the smallest mole
  4. Then convert to whole numbers and you will recieve the empirical formula
  5. By dividing the molar mass of the original sample by the molar mass of the empirical formula you will recieve the factor
  6. This factor will then be multiplied to the subscripts of each element in the empirical formula to give you the molecular formula
'''


# Basically the periodic table
elements = {
    1: {"Symbol": "H", "Name": "Hydrogen", "Atomic Mass": 1.008, "Valencies": [1, -1]},
    2: {"Symbol": "He", "Name": "Helium", "Atomic Mass": 4.0026, "Valencies": [0]},
    3: {"Symbol": "Li", "Name": "Lithium", "Atomic Mass": 6.94, "Valencies": [1]},
    4: {"Symbol": "Be", "Name": "Beryllium", "Atomic Mass": 9.0122, "Valencies": [2]},
    5: {"Symbol": "B", "Name": "Boron", "Atomic Mass": 10.81, "Valencies": [3]},
    6: {"Symbol": "C", "Name": "Carbon", "Atomic Mass": 12.011, "Valencies": [2, 4, -4]},
    7: {"Symbol": "N", "Name": "Nitrogen", "Atomic Mass": 14.007, "Valencies": [3, 5, -3]},
    8: {"Symbol": "O", "Name": "Oxygen", "Atomic Mass": 15.999, "Valencies": [-2]},
    9: {"Symbol": "F", "Name": "Fluorine", "Atomic Mass": 18.998, "Valencies": [-1]},
    10: {"Symbol": "Ne", "Name": "Neon", "Atomic Mass": 20.180, "Valencies": [0]},
    11: {"Symbol": "Na", "Name": "Sodium", "Atomic Mass": 22.990, "Valencies": [1]},
    12: {"Symbol": "Mg", "Name": "Magnesium", "Atomic Mass": 24.305, "Valencies": [2]},
    13: {"Symbol": "Al", "Name": "Aluminium", "Atomic Mass": 26.982, "Valencies": [3]},
    14: {"Symbol": "Si", "Name": "Silicon", "Atomic Mass": 28.085, "Valencies": [4, -4]},
    15: {"Symbol": "P", "Name": "Phosphorus", "Atomic Mass": 30.974, "Valencies": [3, 5, -3]},
    16: {"Symbol": "S", "Name": "Sulfur", "Atomic Mass": 32.06, "Valencies": [2, 4, 6, -2]},
    17: {"Symbol": "Cl", "Name": "Chlorine", "Atomic Mass": 35.45, "Valencies": [1, 3, 5, 7, -1]},
    18: {"Symbol": "Ar", "Name": "Argon", "Atomic Mass": 39.948, "Valencies": [0]},
    19: {"Symbol": "K", "Name": "Potassium", "Atomic Mass": 39.0983, "Valencies": [1]},
    20: {"Symbol": "Ca", "Name": "Calcium", "Atomic Mass": 40.078, "Valencies": [2]},
    21: {"Symbol": "Sc", "Name": "Scandium", "Atomic Mass": 44.956, "Valencies": [3]},
    22: {"Symbol": "Ti", "Name": "Titanium", "Atomic Mass": 47.867, "Valencies": [2, 3, 4]},
    23: {"Symbol": "V", "Name": "Vanadium", "Atomic Mass": 50.942, "Valencies": [2, 3, 4, 5]},
    24: {"Symbol": "Cr", "Name": "Chromium", "Atomic Mass": 51.996, "Valencies": [2, 3, 6]},
    25: {"Symbol": "Mn", "Name": "Manganese", "Atomic Mass": 54.938, "Valencies": [2, 3, 4, 6, 7]},
    26: {"Symbol": "Fe", "Name": "Iron", "Atomic Mass": 55.845, "Valencies": [2, 3]},
    27: {"Symbol": "Co", "Name": "Cobalt", "Atomic Mass": 58.933, "Valencies": [2, 3]},
    28: {"Symbol": "Ni", "Name": "Nickel", "Atomic Mass": 58.693, "Valencies": [2, 3]},
    29: {"Symbol": "Cu", "Name": "Copper", "Atomic Mass": 63.546, "Valencies": [1, 2]},
    30: {"Symbol": "Zn", "Name": "Zinc", "Atomic Mass": 65.38, "Valencies": [2]},
    31: {"Symbol": "Ga", "Name": "Gallium", "Atomic Mass": 69.723, "Valencies": [3]},
    32: {"Symbol": "Ge", "Name": "Germanium", "Atomic Mass": 72.630, "Valencies": [2, 4]},
    33: {"Symbol": "As", "Name": "Arsenic", "Atomic Mass": 74.922, "Valencies": [3, 5, -3]},
    34: {"Symbol": "Se", "Name": "Selenium", "Atomic Mass": 78.971, "Valencies": [2, 4, 6, -2]},
    35: {"Symbol": "Br", "Name": "Bromine", "Atomic Mass": 79.904, "Valencies": [1, 3, 5, -1]},
    36: {"Symbol": "Kr", "Name": "Krypton", "Atomic Mass": 83.798, "Valencies": [0, 2]},
    37: {"Symbol": "Rb", "Name": "Rubidium", "Atomic Mass": 85.468, "Valencies": [1]},
    38: {"Symbol": "Sr", "Name": "Strontium", "Atomic Mass": 87.62, "Valencies": [2]},
    39: {"Symbol": "Y", "Name": "Yttrium", "Atomic Mass": 88.906, "Valencies": [3]},
    40: {"Symbol": "Zr", "Name": "Zirconium", "Atomic Mass": 91.224, "Valencies": [4]},
    41: {"Symbol": "Nb", "Name": "Niobium", "Atomic Mass": 92.906, "Valencies": [3, 5]},
    42: {"Symbol": "Mo", "Name": "Molybdenum", "Atomic Mass": 95.95, "Valencies": [2, 3, 4, 5, 6]},
    43: {"Symbol": "Tc", "Name": "Technetium", "Atomic Mass": 98, "Valencies": [4, 7]},
    44: {"Symbol": "Ru", "Name": "Ruthenium", "Atomic Mass": 101.07, "Valencies": [2, 3, 4, 6, 8]},
    45: {"Symbol": "Rh", "Name": "Rhodium", "Atomic Mass": 102.906, "Valencies": [2, 3]},
    46: {"Symbol": "Pd", "Name": "Palladium", "Atomic Mass": 106.42, "Valencies": [2, 4]},
    47: {"Symbol": "Ag", "Name": "Silver", "Atomic Mass": 107.868, "Valencies": [1]},
    48: {"Symbol": "Cd", "Name": "Cadmium", "Atomic Mass": 112.414, "Valencies": [2]},
    49: {"Symbol": "In", "Name": "Indium", "Atomic Mass": 114.818, "Valencies": [1, 3]},
    50: {"Symbol": "Sn", "Name": "Tin", "Atomic Mass": 118.710, "Valencies": [2, 4]},
    51: {"Symbol": "Sb", "Name": "Antimony", "Atomic Mass": 121.760, "Valencies": [3, 5]},
    52: {"Symbol": "Te", "Name": "Tellurium", "Atomic Mass": 127.60, "Valencies": [2, 4, 6]},
    53: {"Symbol": "I", "Name": "Iodine", "Atomic Mass": 126.904, "Valencies": [1, 3, 5, 7, -1]},
    54: {"Symbol": "Xe", "Name": "Xenon", "Atomic Mass": 131.293, "Valencies": [0, 2, 4, 6, 8]},
    55: {"Symbol": "Cs", "Name": "Caesium", "Atomic Mass": 132.905, "Valencies": [1]},
    56: {"Symbol": "Ba", "Name": "Barium", "Atomic Mass": 137.327, "Valencies": [2]},
    57: {"Symbol": "La", "Name": "Lanthanum", "Atomic Mass": 138.905, "Valencies": [3]},
    58: {"Symbol": "Ce", "Name": "Cerium", "Atomic Mass": 140.116, "Valencies": [3, 4]},
    59: {"Symbol": "Pr", "Name": "Praseodymium", "Atomic Mass": 140.908, "Valencies": [3, 4]},
    60: {"Symbol": "Nd", "Name": "Neodymium", "Atomic Mass": 144.242, "Valencies": [3]},
    61: {"Symbol": "Pm", "Name": "Promethium", "Atomic Mass": 145, "Valencies": [3]},
    62: {"Symbol": "Sm", "Name": "Samarium", "Atomic Mass": 150.36, "Valencies": [2, 3]},
    63: {"Symbol": "Eu", "Name": "Europium", "Atomic Mass": 151.964, "Valencies": [2, 3]},
    64: {"Symbol": "Gd", "Name": "Gadolinium", "Atomic Mass": 157.25, "Valencies": [3]},
    65: {"Symbol": "Tb", "Name": "Terbium", "Atomic Mass": 158.925, "Valencies": [3, 4]},
    66: {"Symbol": "Dy", "Name": "Dysprosium", "Atomic Mass": 162.500, "Valencies": [3]},
    67: {"Symbol": "Ho", "Name": "Holmium", "Atomic Mass": 164.930, "Valencies": [3]},
    68: {"Symbol": "Er", "Name": "Erbium", "Atomic Mass": 167.259, "Valencies": [3]},
    69: {"Symbol": "Tm", "Name": "Thulium", "Atomic Mass": 168.934, "Valencies": [2, 3]},
    70: {"Symbol": "Yb", "Name": "Ytterbium", "Atomic Mass": 173.045, "Valencies": [2, 3]},
    71: {"Symbol": "Lu", "Name": "Lutetium", "Atomic Mass": 174.967, "Valencies": [3]},
    72: {"Symbol": "Hf", "Name": "Hafnium", "Atomic Mass": 178.49, "Valencies": [4]},
    73: {"Symbol": "Ta", "Name": "Tantalum", "Atomic Mass": 180.948, "Valencies": [5]},
    74: {"Symbol": "W", "Name": "Tungsten", "Atomic Mass": 183.84, "Valencies": [2, 3, 4, 5, 6]},
    75: {"Symbol": "Re", "Name": "Rhenium", "Atomic Mass": 186.207, "Valencies": [2, 4, 6, 7]},
    76: {"Symbol": "Os", "Name": "Osmium", "Atomic Mass": 190.23, "Valencies": [2, 3, 4, 6, 8]},
    77: {"Symbol": "Ir", "Name": "Iridium", "Atomic Mass": 192.217, "Valencies": [3, 4]},
    78: {"Symbol": "Pt", "Name": "Platinum", "Atomic Mass": 195.084, "Valencies": [2, 4]},
    79: {"Symbol": "Au", "Name": "Gold", "Atomic Mass": 196.967, "Valencies": [1, 3]},
    80: {"Symbol": "Hg", "Name": "Mercury", "Atomic Mass": 200.592, "Valencies": [1, 2]},
    81: {"Symbol": "Tl", "Name": "Thallium", "Atomic Mass": 204.38, "Valencies": [1, 3]},
    82: {"Symbol": "Pb", "Name": "Lead", "Atomic Mass": 207.2, "Valencies": [2, 4]},
    83: {"Symbol": "Bi", "Name": "Bismuth", "Atomic Mass": 208.980, "Valencies": [3, 5]},
    84: {"Symbol": "Po", "Name": "Polonium", "Atomic Mass": 209, "Valencies": [2, 4, 6]},
    85: {"Symbol": "At", "Name": "Astatine", "Atomic Mass": 210, "Valencies": [-1, 1, 3, 5, 7]},
    86: {"Symbol": "Rn", "Name": "Radon", "Atomic Mass": 222, "Valencies": [0, 2]},
    87: {"Symbol": "Fr", "Name": "Francium", "Atomic Mass": 223, "Valencies": [1]},
    88: {"Symbol": "Ra", "Name": "Radium", "Atomic Mass": 226, "Valencies": [2]},
    89: {"Symbol": "Ac", "Name": "Actinium", "Atomic Mass": 227, "Valencies": [3]},
    90: {"Symbol": "Th", "Name": "Thorium", "Atomic Mass": 232.038, "Valencies": [4]},
    91: {"Symbol": "Pa", "Name": "Protactinium", "Atomic Mass": 231.036, "Valencies": [4, 5]},
    92: {"Symbol": "U", "Name": "Uranium", "Atomic Mass": 238.029, "Valencies": [3, 4, 5, 6]},
    93: {"Symbol": "Np", "Name": "Neptunium", "Atomic Mass": 237, "Valencies": [3, 4, 5, 6, 7]},
    94: {"Symbol": "Pu", "Name": "Plutonium", "Atomic Mass": 244, "Valencies": [3, 4, 5, 6]},
    95: {"Symbol": "Am", "Name": "Americium", "Atomic Mass": 243, "Valencies": [2, 3, 4, 5, 6]},
    96: {"Symbol": "Cm", "Name": "Curium", "Atomic Mass": 247, "Valencies": [3, 4]},
    97: {"Symbol": "Bk", "Name": "Berkelium", "Atomic Mass": 247, "Valencies": [3, 4]},
    98: {"Symbol": "Cf", "Name": "Californium", "Atomic Mass": 251, "Valencies": [2, 3, 4]},
    99: {"Symbol": "Es", "Name": "Einsteinium", "Atomic Mass": 252, "Valencies": [2, 3]},
    100: {"Symbol": "Fm", "Name": "Fermium", "Atomic Mass": 257, "Valencies": [2, 3]},
    101: {"Symbol": "Md", "Name": "Mendelevium", "Atomic Mass": 258, "Valencies": [2, 3]},
    102: {"Symbol": "No", "Name": "Nobelium", "Atomic Mass": 259, "Valencies": [2, 3]},
    103: {"Symbol": "Lr", "Name": "Lawrencium", "Atomic Mass": 266, "Valencies": [3]},
    104: {"Symbol": "Rf", "Name": "Rutherfordium", "Atomic Mass": 267, "Valencies": [4]},
    105: {"Symbol": "Db", "Name": "Dubnium", "Atomic Mass": 268, "Valencies": [5]},
    106: {"Symbol": "Sg", "Name": "Seaborgium", "Atomic Mass": 269, "Valencies": [6]},
    107: {"Symbol": "Bh", "Name": "Bohrium", "Atomic Mass": 270, "Valencies": [7]},
    108: {"Symbol": "Hs", "Name": "Hassium", "Atomic Mass": 277, "Valencies": [8]},
    109: {"Symbol": "Mt", "Name": "Meitnerium", "Atomic Mass": 278, "Valencies": [3, 4]},
    110: {"Symbol": "Ds", "Name": "Darmstadtium", "Atomic Mass": 281, "Valencies": [2, 4]},
    111: {"Symbol": "Rg", "Name": "Roentgenium", "Atomic Mass": 282, "Valencies": [1, 3]},
    112: {"Symbol": "Cn", "Name": "Copernicium", "Atomic Mass": 285, "Valencies": [2]},
    113: {"Symbol": "Nh", "Name": "Nihonium", "Atomic Mass": 286, "Valencies": [1, 3]},
    114: {"Symbol": "Fl", "Name": "Flerovium", "Atomic Mass": 289, "Valencies": [2, 4]},
    115: {"Symbol": "Mc", "Name": "Moscovium", "Atomic Mass": 290, "Valencies": [1, 3]},
    116: {"Symbol": "Lv", "Name": "Livermorium", "Atomic Mass": 293, "Valencies": [2, 4]},
    117: {"Symbol": "Ts", "Name": "Tennessine", "Atomic Mass": 294, "Valencies": [-1, 1, 3, 5]},
    118: {"Symbol": "Og", "Name": "Oganesson", "Atomic Mass": 294, "Valencies": [0]}
}
substance = {} # Stores the elements with their masses

moles = {} # Stores the elements with their number of moles

moleRatios = {} # Blank list to store mole ratios

molecularFormula = {}

empiricalMass = 0 # Stores the mass of the empirical formula 


loopNumb = int(input("\nEnter the number of elements in the substance: ")) 



# Step 1: Adding elements and their percentage to the substance dict
for i in range(1, loopNumb + 1): 
    currentElement = input(f"Enter element {i}'s name: ")
    substance[currentElement] = float(input(f"What is element {i}'s percentage?: "))

# Adding total mass to the dict
substanceMass = float(input("State the mass of the substance: ")) 

# Step 2: Finding the number of moles present (n = m/M)
for element, percentage in substance.items():
    for i in range(1, len(elements)+1):
        if element.lower() == elements[i]["Name"].lower() or element.lower() == elements[i]["Symbol"].lower():
            n = percentage/elements[i]["Atomic Mass"]
            moles[elements[i]["Name"] + " moles"] = n
            break

# Step 3: Finding the mole ratios
for element, moleValues in moles.items():
    moleRatios[element.replace(" moles", "")] = (moleValues/min(moles.values()))

#Step 4: Converting to whole numbers and getting the empirical formula

factor = 1

while True:
    if all(abs(ratio * factor - round(ratio * factor)) < 0.05 for ratio in moleRatios.values()):
        break
    factor += 1

for x, y in moleRatios.items():
    moleRatios[x] = round(y * factor)

for i in elements.keys():
    for j, k in moleRatios.items():
        if j == elements[i]["Name"]:
            empiricalMass = k * elements[i]["Atomic Mass"] + empiricalMass

molecularFactor = substanceMass / empiricalMass

for element, ratio in moleRatios.items():
    for i in elements.keys():
        if element == elements[i]["Name"]:
            molecularFormula[elements[i]["Symbol"]] = round(ratio * molecularFactor)
            break
print("")
print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print("")
print("Empirical Formula:", moleRatios)
print("Molecular Formula:", molecularFormula)
