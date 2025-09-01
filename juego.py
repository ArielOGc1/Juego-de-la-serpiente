# Juego de la Serpiente
import turtle 
import time
import random

class SnakeGame:
    def __init__(self,width= 500, height= 500, color= 'green'):
        '''Inicializa los componentes del juego'''
        self._ancho= width
        self._alto= height
        # Inicializa el lienzo/pantalla
        self.screen= turtle.Screen()
        self.screen.title("Juego snake")
        self.screen.bgcolor(color)
        self.screen.setup(width= width, height= height)
        self.screen.tracer(0)
        # Inicializa la cabeza de la serpiente
        self.snake= turtle.Turtle()
        self.snake.speed(0)
        self.snake.shape('square')
        self.snake.color('black')
        self.snake.penup()
        self.snake.goto(0,0)
        # Inicializa el texto en la pantalla
        self.texto= turtle.Turtle()
        self.texto.speed(0)
        self.texto.shape('square')
        self.texto.color('white')
        self.texto.penup()
        self.texto.hideturtle()
        self.texto.goto(0, (height/2)- 40)
        
        # Inicializacion de la comida de la serpiente
        self.comida= turtle.Turtle()
        self.comida.speed(0)
        self.comida.shape('circle')
        self.comida.color('red')
        self.comida.penup()
        self.comida.goto(0, 100)
        # Atributos de la clase
        self._direccion= None
        self._delay= 0.1
        self._score= 0
        self._high_score= 0
        self.snake_cuerpo= []
        # Movimiento de la serpiente
        self.screen.listen()
        self.screen.onkeypress(self.up, 'w')
        self.screen.onkeypress(self.down, 's')
        self.screen.onkeypress(self.left, 'a')
        self.screen.onkeypress(self.right, 'd')
        # Sacamos el texto por pantalla
        self._print_score()
    
    def up(self):
        '''Apunta la serpiente hacia arriba'''
        if self._direccion != 'down':
            self._direccion= 'up'
        
    def down(self):
        '''Apunta la serpiente hacia abajo'''
        if self._direccion != 'up':
            self._direccion= 'down'
        
    def left(self):
        '''Apunta la serpiente hacia la izquierda'''
        if self._direccion != 'right':
            self._direccion = 'left'
        
    def right(self):
        '''Apunta la serpiente hacia la derecha'''
        if self._direccion != 'left':
            self._direccion= 'right'
        
    def move(self):
        '''Mueve a la serpiente'''
        # Obtener las coordenadas de la cabeza de la serpiente
        hx, hy= self.snake.xcor(), self.snake.ycor()

        # Mover el cuerpo de la serpiente
        for i in range(len(self.snake_cuerpo)-1, 0, -1):
            x= self.snake_cuerpo[i-1].xcor()
            y= self.snake_cuerpo[i-1].ycor()
            self.snake_cuerpo[i].goto(x, y)

        # Mover el segmento mas cercano a la cabeza
        if len(self.snake_cuerpo) > 0:
            self.snake_cuerpo[0].goto(hx, hy)
            
        if self._direccion == 'up':
   
            self.snake.sety(hy + 20)
        elif self._direccion == 'down':
      
            self.snake.sety(hy - 20)
        elif self._direccion == 'left':
          
            self.snake.setx(hx - 20)
        elif self._direccion == 'right':
         
            self.snake.setx(hx + 20)
    def jugar(self):
        while True:
            self.screen.update()
            self.collision()
            self.collision_food()
            self.collision_body()
            time.sleep(self._delay)
            self.move()
        self.screen.mainloop()

    def collision(self):
        bxcor= (self._ancho // 2) - 10
        bycor= (self._alto // 2) - 10
        if self.snake.xcor() > bxcor or self.snake.xcor() < -bxcor or self.snake.ycor() > bycor or self.snake.ycor() < -bycor:
            self._reset()

    def collision_food(self):
        if self.snake.distance(self.comida) < 20:
            # Mover la comida a un lugar aleatorio
            bxcor= (self._ancho // 2) - 10
            bycor= (self._alto // 2) - 10 
            x= random.randint(-bxcor, bxcor)
            y= random.randint(-bycor, bycor)
            self.comida.goto(x, y)
            # Incrementar el cuerpo de la serpiente
            self.increase_body()
            # Reducir el delay
            self._delay -= 0.001
            # Aumentar la puntuacion
            self._score += 10
            self._print_score()

    def collision_body(self):
        for s in self.snake_cuerpo:
            if s.distance(self.snake) < 20:
                self._reset()

    def increase_body(self):
        segmento= turtle.Turtle()
        segmento.speed(0)
        segmento.shape('square')
        segmento.color('black')
        segmento.penup()
        self.snake_cuerpo.append(segmento)

    def _reset(self):
        time.sleep(0.5)
        self.snake.goto(0,0)
        self._direccion= None
        self.texto.clear()
        self._print_score()
        # Reiniciamos el cuerpo de la serpiente
        for s in self.snake_cuerpo:
            s.ht() # Oculta el segmento
        # Limpiar lista de segmentos
        self.snake_cuerpo.clear()
        # Reiniciar el delay
        self._delay= 0.1
        # Reiniciar el score
        if self._score > self._high_score:
            self._high_score = self._score
        self._score= 0
        self._print_score()
    
    def _print_score(self):
        self.texto.clear()
        self.texto.write('Puntos: {} Record: : {}'.format(self._score, self._high_score), align= 'center', font= ('Courier', 24, 'normal'))


juego= SnakeGame()
juego.jugar()