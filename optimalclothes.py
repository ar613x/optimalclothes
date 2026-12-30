colors = [
    {"name": "White",            "hex": "#F2F3F4"},
    {"name": "Black",            "hex": "#222222"},
    {"name": "Yellow",           "hex": "#F3C300"},
    {"name": "Purple",           "hex": "#875692"},
    {"name": "Orange",           "hex": "#F38400"},
    {"name": "Light Blue",       "hex": "#A1CAF1"},
    {"name": "Red",              "hex": "#BE0032"},
    {"name": "Sand",             "hex": "#C2B280"},
    {"name": "Gray",             "hex": "#848482"},
    {"name": "Green",            "hex": "#009966"},
    {"name": "Pink",             "hex": "#E68FAC"},
    {"name": "Cerulean Blue",    "hex": "#0067A5"},
    {"name": "Peach",            "hex": "#F99379"},
    {"name": "Violet",           "hex": "#604E97"},
    {"name": "Orange-Yellow",    "hex": "#F6A600"},
    {"name": "Radish",           "hex": "#B3446C"},
    {"name": "Greenish-Yellow",  "hex": "#D6C900"},
    {"name": "Maroon",           "hex": "#882D17"},
    {"name": "Olive Green",      "hex": "#84AD00"},
    {"name": "Brown",            "hex": "#654522"},
    {"name": "Red-Orange",       "hex": "#E25822"},
    {"name": "Dark Olive Green", "hex": "#2B3D26"},
    {"name": "Teal",             "hex": "#00A8B5"},
    {"name": "Indigo",           "hex": "#4B1D78"},
]

def print_clothes(start_day, end_day):
    for i in range(start_day - 1, end_day):
        si_c = i % 24
        c_c = (i // 24) % 18
        p_c = (i // (24 * 18)) % 12
        sh_c = (i // (24 * 18 * 12)) % 6

        print(f"Day #: {i + 1}")
        print(f"Shirt Color: {colors[si_c]['name']}")
        print(f"Jacket Color: {colors[c_c]['name']}")
        print(f"Pant Color: {colors[p_c]['name']}")
        print(f"Shoe Color: {colors[sh_c]['name']}\n")

try:
    input_start = int(input("Start Day? "))
    input_end = int(input("End Day? "))
except ValueError:
    print("Please input a whole number!")
else:
    if input_start <= 0 or input_end <= 0:
        print("Please input a positive number!")
    elif input_start > input_end:
        print("Start day must be less than or equal to end day!")
    elif input_start > 29220 or input_end > 29220:
        print("Oh please, we all know you're not going to live that long")
    else:
        print_clothes(input_start, input_end)
