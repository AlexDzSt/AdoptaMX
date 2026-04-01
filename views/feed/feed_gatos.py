from views.feed import vista_feed # Importas la función original

def vista_feed_gatos(page):
    return vista_feed(page, categoria_inicial="Gato")
