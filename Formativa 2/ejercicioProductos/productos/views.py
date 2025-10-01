from django.shortcuts import render

def index(request):
    categorias = {
        'electronica': [
            {'nombre': 'Mac', 'imagen': 'placeholder.png'},
            {'nombre': 'iPhone', 'imagen': 'placeholder.png'},
            {'nombre': 'Playstation', 'imagen': 'placeholder.png'},
        ],
        'juguetes': [
            {'nombre': 'Auto', 'imagen': 'placeholder.png'},
            {'nombre': 'Pelota de Futbol', 'imagen': 'placeholder.png'},
            {'nombre': 'Figura de Acción', 'imagen': 'placeholder.png'},
        ],
        'ropa': [
            {'nombre': 'Pantalones', 'imagen': 'placeholder.png'},
            {'nombre': 'Chaqueta', 'imagen': 'placeholder.png'},
            {'nombre': 'Camisa', 'imagen': 'placeholder.png'},
        ],
    }
    return render(request, 'productos/index.html', {'categorias': categorias})

def productos_categoria(request, categoria_nombre):
    productos_disponibles = {
        'electronica': [
            {'nombre': 'Mac', 'imagen': 'placeholder.png'},
            {'nombre': 'iPhone', 'imagen': 'placeholder.png'},
            {'nombre': 'Playstation', 'imagen': 'placeholder.png'},
        ],
        'juguetes': [
            {'nombre': 'Auto', 'imagen': 'placeholder.png'},
            {'nombre': 'Pelota de Futbol', 'imagen': 'placeholder.png'},
            {'nombre': 'Figura de Acción', 'imagen': 'placeholder.png'},
        ],
        'ropa': [
            {'nombre': 'Pantalones', 'imagen': 'placeholder.png'},
            {'nombre': 'Chaqueta', 'imagen': 'placeholder.png'},
            {'nombre': 'Camisa', 'imagen': 'placeholder.png'},
        ],
    }
    productos = productos_disponibles.get(categoria_nombre, [])
    return render(request, 'productos/productos_categoria.html', {'categoria_nombre': categoria_nombre, 'productos': productos})