"""
Base de conocimiento: Representación del grafo del Metro del Valle de Aburrá.
Las conexiones actúan como reglas lógicas de transición con su respectivo costo en kilómetros.
"""

grafo_metro = {
    'Sabaneta': {'La Estrella': 1.5, 'Itagüí': 1.8},
    'La Estrella': {'Sabaneta': 1.5},
    'Itagüí': {'Sabaneta': 1.8, 'Envigado': 1.5},
    'Envigado': {'Itagüí': 1.5, 'Ayurá': 1.2},
    'Ayurá': {'Envigado': 1.2, 'Aguacatala': 1.5},
    'Aguacatala': {'Ayurá': 1.5, 'Poblado': 2.0},
    'Poblado': {'Aguacatala': 2.0, 'Industriales': 1.8},
    'Industriales': {'Poblado': 1.8, 'Exposiciones': 1.0},
    'Exposiciones': {'Industriales': 1.0, 'Alpujarra': 0.8},
    'Alpujarra': {'Exposiciones': 0.8, 'San Antonio': 0.8},
    'San Antonio': {'Alpujarra': 0.8, 'Parque Berrío': 0.8, 'Cisneros': 1.2}, 
    'Parque Berrío': {'San Antonio': 0.8},
    'Cisneros': {'San Antonio': 1.2, 'Suramericana': 1.0},
    'Suramericana': {'Cisneros': 1.0, 'Estadio': 1.2},
    'Estadio': {'Suramericana': 1.2, 'Floresta': 1.5},
    'Floresta': {'Estadio': 1.5, 'Santa Lucía': 1.2},
    'Santa Lucía': {'Floresta': 1.2, 'San Javier': 1.5},
    'San Javier': {'Santa Lucía': 1.5}
}