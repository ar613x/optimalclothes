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
final = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Full Clothes List</title>
<link rel="stylesheet" href="style.css">
<link rel="icon" type="image/x-icon" href="/icoar.ico">
<script src="js.js" defer></script>
<script src="navbar.js" defer></script>
</head>
<body>
    <a href="settings.html">
        <img src="/buttonclicker/setting.png" alt="Settings" id="settingsicon">
    </a>
    <h1>Full Clothes List</h1>
    <p>I don't know why you'd want this, but here it is:</p>'''
final += "<ol>" 
for i in range(29200):
    si_c = i % 24
    c_c = (i // 24) % 18
    p_c = (i // (24 * 18)) % 12
    sh_c = (i // (24 * 18 * 12)) % 6
    final += "<li><p>"
    final += f"Shirt Color: {colors[si_c]['name']} <br> Jacket Color: {colors[c_c]['name']} <br> Pant Color: {colors[p_c]['name']} <br> Shoe Color: {colors[sh_c]['name']}<br>"
    final += "</p></li><br>"
final += "</ol>"
final += '''</body>
</html>'''
print(final)