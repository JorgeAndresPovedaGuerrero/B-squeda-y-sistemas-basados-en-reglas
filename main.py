from data.grafo_metro import grafo_metro
from data.heuristicas import heuristica_san_javier
from algorithms.a_estrella import busqueda_a_estrella

def ejecutar_sistema():
    print("=====================================================")
    print("  SISTEMA INTELIGENTE DE RUTAS - VALLE DE ABURRÁ")
    print("=====================================================")
    
    # Personalizado para iniciar en Sabaneta
    punto_partida = 'Sabaneta'
    punto_destino = 'San Javier'
    
    print(f"\nCalculando la mejor ruta desde {punto_partida} hasta {punto_destino} usando IA...\n")
    
    ruta_optima, kilometros = busqueda_a_estrella(grafo_metro, heuristica_san_javier, punto_partida, punto_destino)
    
    if ruta_optima:
        print("¡Ruta óptima encontrada!")
        print(" -> ".join(ruta_optima))
        print(f"\nDistancia total calculada: {kilometros:.1f} kilómetros.")
    else:
        print("No se encontró una ruta posible.")
        
    print("\n=====================================================")

if __name__ == "__main__":
    ejecutar_sistema()