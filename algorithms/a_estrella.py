import heapq

def busqueda_a_estrella(grafo, heuristica, inicio, objetivo):
    """
    Algoritmo de búsqueda heurística A*.
    Calcula la ruta óptima basándose en la función f(n) = g(n) + h(n)
    """
    estaciones_por_visitar = []
    heapq.heappush(estaciones_por_visitar, (0, inicio))
    
    costo_acumulado = {inicio: 0}
    origen = {inicio: None}
    
    while estaciones_por_visitar:
        _, nodo_actual = heapq.heappop(estaciones_por_visitar)
        
        if nodo_actual == objetivo:
            ruta = []
            estacion_rastreo = nodo_actual
            while estacion_rastreo is not None:
                ruta.append(estacion_rastreo)
                estacion_rastreo = origen[estacion_rastreo]
            ruta.reverse()
            return ruta, costo_acumulado[objetivo]
        
        for vecino, costo_viaje in grafo[nodo_actual].items():
            nuevo_costo = costo_acumulado[nodo_actual] + costo_viaje
            
            if vecino not in costo_acumulado or nuevo_costo < costo_acumulado[vecino]:
                costo_acumulado[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica[vecino]
                heapq.heappush(estaciones_por_visitar, (prioridad, vecino))
                origen[vecino] = nodo_actual
                
    return None, 0