from gestor_votantes import GestorVotantes

def main():
    gestor = GestorVotantes() #2 uno del objeto y una de la asignacion
    gestor.ingresar_votantes() #12n+2
    gestor.mostrar_resultados()#8n+18

if __name__ == "__main__": #1
    main()
    
    #f(n)= 20n+23
    #O(g(n))= O(n)