from graphviz import Digraph


# Nodo del árbol

class Nodo:
    def _init_(self, valor, hijos=None):
        self.valor = valor
        self.hijos = hijos if hijos else []



# Dibujar árbol

def dibujar_arbol(nodo, dot=None, parent=None, count=None):
    if count is None:
        count = [0]

    if dot is None:
        dot = Digraph()

    node_id = str(count[0])
    count[0] += 1

    dot.node(node_id, nodo.valor)

    if parent is not None:
        dot.edge(parent, node_id)

    for hijo in nodo.hijos:
        dibujar_arbol(hijo, dot, node_id, count)

    return dot



# Parser basado en la gramática

class Parser:
    def _init_(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def actual(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consumir(self, token):
        if self.actual() == token:
            self.pos += 1
        else:
            raise SyntaxError(f"Se esperaba {token} y se encontró {self.actual()}")

    # E → T { + T }
    def E(self):
        nodo = Nodo("E", [self.T()])

        while self.actual() == '+':
            op = self.actual()
            self.consumir('+')
            nodo = Nodo("E", [nodo, Nodo(op), self.T()])

        return nodo

    # T → F { * F }
    def T(self):
        nodo = Nodo("T", [self.F()])

        while self.actual() == '*':
            op = self.actual()
            self.consumir('*')
            nodo = Nodo("T", [nodo, Nodo(op), self.F()])

        return nodo

    # F → id | num | ( E )
    def F(self):
        token = self.actual()

        if token == '(':
            self.consumir('(')
            nodo_E = self.E()
            self.consumir(')')
            return Nodo("F", [Nodo('('), nodo_E, Nodo(')')])

        elif token == 'id' or token == 'num':
            self.consumir(token)
            return Nodo("F", [Nodo(token)])

        else:
            raise SyntaxError("Error en F")


# MAIN

if _name_ == "_main_":

#cambiar las cadenas para probar 
    tokens = ["num", "+", "num", "*", "num"]
    # Ejemplos:
    # ["num","+","num"]
    # ["num","+","num","*","num"]
    # ["num","+","num","*","(","num","-","num",")"]  (si agregas - luego)

    parser = Parser(tokens)
    arbol = parser.E()

    dot = dibujar_arbol(arbol)
    dot.render("arbol", format="png", view=True)