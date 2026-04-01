# En feed_perros.py
from views.feed import vista_feed

def vista_feed_perros(page):
    return vista_feed(page, categoria_inicial="Perro")
