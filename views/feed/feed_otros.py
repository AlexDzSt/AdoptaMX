from views.feed import vista_feed # Importas la función original

def vista_feed_otros(page):
    return vista_feed(page, categoria_inicial="Otros")
