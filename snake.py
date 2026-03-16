import curses
import random

def main(stdscr):
    # Setup
    curses.curs_set(0)
    stdscr.nodelay(1)
    stdscr.timeout(100)
    
    h, w = stdscr.getmaxyx()
    snake_y = h // 2
    snake_x = w // 2
    snake = [[snake_y, snake_x], [snake_y, snake_x - 1], [snake_y, snake_x - 2]]
    
    food = [random.randint(1, h - 2), random.randint(1, w - 2)]
    stdscr.addch(food[0], food[1], '🍎')
    
    key = curses.KEY_RIGHT
    
    while True:
        stdscr.border()
        next_key = stdscr.getch()
        key = key if next_key == -1 else next_key
        
        # Determine new head
        new_head = [snake[0][0], snake[0][1]]
        if key == curses.KEY_DOWN: new_head[0] += 1
        if key == curses.KEY_UP: new_head[0] -= 1
        if key == curses.KEY_LEFT: new_head[1] -= 1
        if key == curses.KEY_RIGHT: new_head[1] += 1
        
        # Check collision with walls or self
        if (new_head[0] in [0, h - 1] or 
            new_head[1] in [0, w - 1] or 
            new_head in snake):
            break
            
        snake.insert(0, new_head)
        
        # Check if eating food
        if snake[0] == food:
            food = [random.randint(1, h - 2), random.randint(1, w - 2)]
            stdscr.addch(food[0], food[1], '🍎')
        else:
            tail = snake.pop()
            stdscr.addch(tail[0], tail[1], ' ')
            
        stdscr.addch(snake[0][0], snake[0][1], '🐍')
        
        # Exit on 'q'
        if key == ord('q'):
            break

if __name__ == "__main__":
    curses.wrapper(main)
